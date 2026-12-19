"""Tool definitions the model can call. The schema guides the model; the tool code must still check every argument."""

GET_METRIC = {
    "type": "function",
    "function": {
        "name": "get_metric",
        "description": (
            "Governed CEEI building-energy figures for one BC place, energy type and set of years (2007-2022). "
            "Returns values with unit, coverage and status notes, and a citation. "
            "No forecasts, per-capita or household figures."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "metric": {
                    "type": "string",
                    "enum": ["consumption_utility", "emissions_utility", "consumption_per_connection"],
                    "description": "Which governed metric to look up.",
                },
                "place_type": {
                    "type": "string",
                    "enum": ["community", "region", "province"],
                    "description": "community = a municipality or unincorporated area; region = a regional district; province = all of BC.",
                },
                "place_name": {
                    "type": "string",
                    # The user's spelling, not CEEI's: the tool does the matching, so a typo reaches its
                    # close-names check instead of being silently corrected by the model.
                    "description": (
                        "The place's name, spelled exactly as the user spelled it even if it looks misspelled: "
                        "don't correct the spelling. Drop a possessive 's and words such as 'region', "
                        "'regional district' or 'city of'. The tool matches the name to CEEI's names, ignoring "
                        "case, and suggests close names when there is no match. Leave out for province."
                    ),
                },
                "energy_type": {
                    "type": "string",
                    "enum": ["ELEC", "NG", "PPRO", "RNG"],
                    "description": "ELEC = electricity, NG = natural gas, PPRO = piped propane, RNG = renewable natural gas.",
                },
                "sub_sector": {
                    "type": "string",
                    "enum": ["Res", "CSMI", "MIXED"],
                    "description": "Res = residential; CSMI = commercial and small-medium industrial; MIXED = mixed-use accounts, BC Hydro only, from 2021. Leave out for all sub-sectors.",
                },
                "years": {
                    "type": "array",
                    "items": {"type": "integer", "minimum": 2007, "maximum": 2022},
                    "description": "Years to return. CEEI has no data for 2008, 2009 or 2011.",
                },
            },
            "required": ["metric", "place_type", "energy_type", "years"],
        },
    },
}

COMPARE_YEARS = {
    "type": "function",
    "function": {
        "name": "compare_years",
        "description": (
            "Change in a governed CEEI figure between two years for one BC place and energy type. "
            "Computes the change itself (absolute and percent), with coverage for both years and a citation. "
            "Use this for 'since', 'change' or 'growth' questions; don't subtract figures yourself."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "metric": {
                    "type": "string",
                    "enum": ["consumption_utility", "emissions_utility"],
                    "description": "Which governed metric to compare.",
                },
                "place_type": GET_METRIC["function"]["parameters"]["properties"]["place_type"],
                "place_name": GET_METRIC["function"]["parameters"]["properties"]["place_name"],
                "energy_type": GET_METRIC["function"]["parameters"]["properties"]["energy_type"],
                "sub_sector": GET_METRIC["function"]["parameters"]["properties"]["sub_sector"],
                "start_year": {"type": "integer", "minimum": 2007, "maximum": 2022,
                               "description": "Earlier year. CEEI has no data for 2008, 2009 or 2011."},
                "end_year": {"type": "integer", "minimum": 2007, "maximum": 2022,
                             "description": "Later year."},
            },
            "required": ["metric", "place_type", "energy_type", "start_year", "end_year"],
        },
    },
}

TOOLS = [GET_METRIC, COMPARE_YEARS]
