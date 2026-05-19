def merge_configs(base: dict, override: dict) -> dict:
    """
    Recursively merge override into base.
    Nested dicts are deep-merged instead of overwritten.
    """
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_configs(result[key], value)
        else:
            result[key] = value
    return result