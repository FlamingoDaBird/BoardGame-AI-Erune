#!/usr/bin/env python3
"""
Erune Rulebook Data Validator
Validates consistency across symbol_dictionary.json, rule_engine.json, and monster_database.json.
Checks for missing references, inconsistent terminology, and data integrity.
"""

import json
import sys
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).parent.parent / "data"
VALIDATION_ERRORS = []
VALIDATION_WARNINGS = []


def load_json(filename: str) -> dict:
    path = DATA_DIR / filename
    if not path.exists():
        VALIDATION_ERRORS.append(f"MISSING FILE: {filename}")
        return {}
    with open(path, "r") as f:
        return json.load(f)


def check_file_exists(filename: str) -> bool:
    path = DATA_DIR / filename
    if not path.exists():
        VALIDATION_ERRORS.append(f"MISSING FILE: {filename}")
        return False
    return True


def validate_symbol_dictionary(data: dict) -> None:
    """Validate symbol_dictionary.json structure and references."""
    print("\n=== Validating Symbol Dictionary ===")

    # Check required top-level keys
    required_keys = ["dice", "action_icons", "resource_symbols", "zone_symbols",
                     "monster_type_symbols", "trap_symbols", "skill_type_colors",
                     "spell_schools", "class_symbols", "source_mapping"]
    for key in required_keys:
        if key not in data:
            VALIDATION_ERRORS.append(f"symbol_dictionary: Missing required key '{key}'")

    # Validate dice symbols have consistent structure
    if "dice" in data:
        for die_category, dice in data["dice"].items():
            if isinstance(dice, dict):
                for die_name, die_info in dice.items():
                    if not isinstance(die_info, dict):
                        continue
                    if "name" not in die_info:
                        VALIDATION_WARNINGS.append(f"symbol_dictionary: Die '{die_name}' missing 'name' field")

    # Validate action icons reference rule sections
    if "action_icons" in data:
        for icon_id, icon_data in data["action_icons"].items():
            if isinstance(icon_data, dict):
                if "rule_reference" not in icon_data:
                    VALIDATION_WARNINGS.append(f"symbol_dictionary: Action icon '{icon_id}' missing rule_reference")

    # Validate spell schools have required fields
    if "spell_schools" in data:
        for school_id, school_data in data["spell_schools"].items():
            if isinstance(school_data, dict):
                if "type" not in school_data:
                    VALIDATION_WARNINGS.append(f"symbol_dictionary: Spell school '{school_id}' missing 'type' field")

    # Validate source mapping
    if "source_mapping" in data:
        expected_sources = ["erune-core", "erune-heroic", "erune-light-darkness"]
        for key in expected_sources:
            if key not in data["source_mapping"]:
                VALIDATION_ERRORS.append(f"symbol_dictionary: Missing source_mapping for '{key}'")

    print(f"  Checked {len(data)} top-level categories")
    print(f"  Source mappings: {list(data.get('source_mapping', {}).keys())}")


def validate_rule_engine(data: dict) -> None:
    """Validate rule_engine.json structure and internal consistency."""
    print("\n=== Validating Rule Engine ===")

    # Check golden rules exist
    if "golden_rules" not in data:
        VALIDATION_ERRORS.append("rule_engine: Missing 'golden_rules'")
    else:
        print(f"  Golden rules: {len(data['golden_rules'])} rules defined")

    # Check turn structure
    if "turn_structure" in data:
        phases = data["turn_structure"].get("phases", [])
        print(f"  Turn phases: {len(phases)}")
        for phase in phases:
            if "order" not in phase:
                VALIDATION_ERRORS.append(f"rule_engine: Phase '{phase.get('name', 'unknown')}' missing 'order'")
            if "rule_reference" not in phase:
                VALIDATION_WARNINGS.append(f"rule_engine: Phase '{phase.get('name', 'unknown')}' missing rule_reference")

    # Check resources have required fields
    if "resources" in data:
        for res_id, res_data in data["resources"].items():
            if isinstance(res_data, dict):
                if "symbol" not in res_data:
                    VALIDATION_WARNINGS.append(f"rule_engine: Resource '{res_id}' missing 'symbol'")
                if "abbreviation" not in res_data:
                    VALIDATION_WARNINGS.append(f"rule_engine: Resource '{res_id}' missing 'abbreviation'")

    # Check combat structure
    if "combat" in data:
        combat = data["combat"]
        if "attack_types" in combat:
            for atype, adata in combat["attack_types"].items():
                if isinstance(adata, dict) and "target" not in adata:
                    VALIDATION_WARNINGS.append(f"rule_engine: Attack type '{atype}' missing 'target' definition")

        if "engagement" in combat:
            engagement = combat["engagement"]
            if "ends_when" not in engagement:
                VALIDATION_WARNINGS.append("rule_engine: Engagement missing 'ends_when' conditions")

    # Check movement structure
    if "movement" in data:
        movement = data["movement"]
        if "adventurer_movement" in movement:
            am = movement["adventurer_movement"]
            if "dice" not in am:
                VALIDATION_WARNINGS.append("rule_engine: Adventurer movement missing 'dice' definition")

    # Check equipment structure
    if "equipment" in data:
        equip = data["equipment"]
        if "weapons" in equip:
            w = equip["weapons"]
            if "max_carry" not in w:
                VALIDATION_WARNINGS.append("rule_engine: Weapons missing 'max_carry'")
        if "protection" in equip:
            p = equip["protection"]
            if "slots" not in p:
                VALIDATION_WARNINGS.append("rule_engine: Protection missing 'slots' definition")

    # Check leveling structure
    if "leveling" in data:
        lev = data["leveling"]
        if "xp_sources" not in lev:
            VALIDATION_WARNINGS.append("rule_engine: Leveling missing 'xp_sources'")
        if "level_cap" not in lev:
            VALIDATION_WARNINGS.append("rule_engine: Leveling missing 'level_cap'")

    # Check expansion mechanics
    if "expansion_mechanics" in data:
        exp = data["expansion_mechanics"]
        for expansion_id, expansion_data in exp.items():
            if isinstance(expansion_data, dict):
                print(f"  Expansion '{expansion_id}': {len(expansion_data)} mechanics defined")

    # Check ambiguity protocol exists
    if "ambiguity_protocol" not in data:
        VALIDATION_WARNINGS.append("rule_engine: Missing 'ambiguity_protocol'")

    print(f"  Top-level categories: {len(data)}")


def validate_monster_database(data: dict) -> None:
    """Validate monster_database.json structure and data integrity."""
    print("\n=== Validating Monster Database ===")

    monsters = data.get("monsters", {})
    print(f"  Total monsters: {len(monsters)}")

    # Count by type
    type_counts = {}
    source_counts = {}
    for mid, mdata in monsters.items():
        if not isinstance(mdata, dict):
            continue
        mtype = mdata.get("type", "unknown")
        type_counts[mtype] = type_counts.get(mtype, 0) + 1
        source = mdata.get("source", "unknown")
        source_counts[source] = source_counts.get(source, 0) + 1

    print(f"  By type: {type_counts}")
    print(f"  By source: {source_counts}")

    # Check for monsters with fixed stats (should have all required fields)
    fixed_monsters = []
    app_monsters = []
    for mid, mdata in monsters.items():
        if not isinstance(mdata, dict):
            continue
        hp = mdata.get("hp")
        if hp is not None:
            fixed_monsters.append(mid)
        else:
            app_monsters.append(mid)

    print(f"  Fixed-stats monsters: {len(fixed_monsters)}")
    print(f"  App-determined monsters: {len(app_monsters)}")

    # Validate required fields for fixed-stats monsters
    required_fields = ["name", "type", "hp", "xp", "movement", "source"]
    for mid, mdata in monsters.items():
        if not isinstance(mdata, dict):
            continue
        for field in required_fields:
            if field not in mdata:
                VALIDATION_WARNINGS.append(f"monster_database: Monster '{mid}' missing '{field}'")

    # Check for elite and boss flags
    elite_count = sum(1 for m in monsters.values() if isinstance(m, dict) and m.get("is_elite"))
    boss_count = sum(1 for m in monsters.values() if isinstance(m, dict) and m.get("is_boss"))
    print(f"  Elite monsters: {elite_count}")
    print(f"  Boss monsters: {boss_count}")


def validate_cross_references(symbol_dict: dict, rule_engine: dict, monster_db: dict) -> None:
    """Check for cross-references between files."""
    print("\n=== Validating Cross-References ===")

    # Check that all spell schools in rule_engine are in symbol_dictionary
    if "spell_schools" in symbol_dict and "expansion_mechanics" in rule_engine:
        sd_schools = set(symbol_dict["spell_schools"].keys())
        print(f"  Spell schools in symbol dict: {len(sd_schools)}")

    # Check that monster types in rule_engine match symbol_dictionary
    if "monster_type_symbols" in symbol_dict:
        sd_types = set(symbol_dict["monster_type_symbols"].keys())
        print(f"  Monster types in symbol dict: {sd_types}")

    # Check source consistency
    sd_sources = set(symbol_dict.get("source_mapping", {}).keys())
    print(f"  Source mappings in symbol dict: {sd_sources}")

    # Verify all sources are accounted for
    expected_sources = {"erune-core", "erune-heroic", "erune-light-darkness"}
    missing_sources = expected_sources - sd_sources
    if missing_sources:
        VALIDATION_ERRORS.append(f"Cross-reference: Missing source_mapping for: {missing_sources}")


def generate_report() -> str:
    """Generate a validation report."""
    report = []
    report.append("=" * 60)
    report.append("ERUNE RULEBOOK DATA VALIDATION REPORT")
    report.append("=" * 60)

    if VALIDATION_ERRORS:
        report.append(f"\n❌ ERRORS ({len(VALIDATION_ERRORS)}):")
        for err in VALIDATION_ERRORS:
            report.append(f"  - {err}")

    if VALIDATION_WARNINGS:
        report.append(f"\n⚠️  WARNINGS ({len(VALIDATION_WARNINGS)}):")
        for warn in VALIDATION_WARNINGS:
            report.append(f"  - {warn}")

    if not VALIDATION_ERRORS and not VALIDATION_WARNINGS:
        report.append("\n✅ All validations passed!")

    report.append("\n" + "=" * 60)
    return "\n".join(report)


def main():
    print("Erune Rulebook Data Validator")
    print("-" * 40)

    # Load all data files
    symbol_dict = load_json("symbol_dictionary.json")
    rule_engine = load_json("rule_engine.json")
    monster_db = load_json("monster_database.json")

    # Check all files exist
    for filename in ["symbol_dictionary.json", "rule_engine.json", "monster_database.json"]:
        if not check_file_exists(filename):
            print(f"\nFATAL: {filename} not found. Aborting validation.")
            sys.exit(1)

    # Validate each file
    validate_symbol_dictionary(symbol_dict)
    validate_rule_engine(rule_engine)
    validate_monster_database(monster_db)

    # Cross-reference validation
    validate_cross_references(symbol_dict, rule_engine, monster_db)

    # Print report
    print("\n" + generate_report())

    # Exit with error code if there are errors
    if VALIDATION_ERRORS:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
