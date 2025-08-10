from src.db.conn import create_dsql_engine
from sqlalchemy.orm import Session
from src.crud.equipment import get_all_equipments
from src.helpers.parser import format_equipment
import json

dsql_engine = create_dsql_engine()
session = Session(dsql_engine)

def lambda_handler(event, context):
    params = event.get("queryStringParameters", {})
    page = int(params.get("page", 1))
    pageSize = int(params.get("pageSize", 10))

    print("page", page, "pageSize", pageSize)

    offset = (page - 1) * pageSize

    equipment_rows = get_all_equipments(session, offset=offset, pageSize=pageSize)

    response = {
        "equipments": [format_equipment(equipment) for equipment in equipment_rows.get("equipments")],
        "page": page,
        "pageSize": pageSize,
        "total": equipment_rows.get("total"),
    }

    return json.dumps(response), 