import json

def parse_text_list_column(text_list):
    if "," in text_list:
        return ','.split(text_list)

    if len(text_list) > 0:
        return [text_list]
    
    return []

def format_equipment(eq_row):
    return {
        "id": str(eq_row.id),
        "name": eq_row.name,
        "rarity": eq_row.rarity,
        "location": parse_text_list_column(eq_row.location),
        "type": { 
            "name" : eq_row.type_name, 
            "image" : eq_row.type_image 
            },
        "element": eq_row.element,
        "stats": { 
            "hp": eq_row.hp, 
            "def": eq_row.defense, 
            "attack": eq_row.attack 
            },
        "skill": { 
            "description": eq_row.skill_description, 
            "cooldown": eq_row.skill_cooldown, 
            "break": eq_row.skill_break 
            },
        "passive_effects": parse_text_list_column(eq_row.passive_effects),
        "lore": eq_row.lore,
        "images_url": json.loads(eq_row.images_url),
        "tags": parse_text_list_column(eq_row.tags)
    }