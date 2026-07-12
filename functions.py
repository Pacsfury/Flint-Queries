import operator

# Mapa d'operadors suportats per Flint
OPERATORS = {
    "==": operator.eq,
    "!=": operator.ne,
    ">":  operator.gt,
    "<":  operator.lt,
    ">=": operator.ge,
    "<=": operator.le
}


buffer: dict = {}

def newTable(name: str, tree: dict):
    tree[name.strip()] = {}

def writeHeader(header: list, tree: dict, ptr: str, types: list):
    cleaned_headers = [h.strip() for h in header]
    cleaned_types = [t.strip() for t in types]
    
    tree[ptr]["headers"] = cleaned_headers
    tree[ptr]["headersType"] = cleaned_types

def _parse_value(val: str):
    val = val.strip()
    if val.lower() == "true": return True
    if val.lower() == "false": return False
    if val.isdigit() or (val.startswith('-') and val[1:].isdigit()):
        return int(val)
    try:
        return float(val)
    except ValueError:
        pass

    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    return val

def insertItem(where: str, what: str):
    buffer[where.strip()] = _parse_value(what)

def _get_type_name(value) -> str:
    if isinstance(value, bool): return "boolean"
    if isinstance(value, int): return "integer"
    if isinstance(value, float): return "float"
    if isinstance(value, str): return "string"
    return type(value).__name__

def pushItem(tree: dict, ptr: str):
    if ptr not in tree:
        raise KeyError(f"Table doesn't exist ('{ptr}'). Maybe do a GOTO?")
        
    if "headers" not in tree[ptr] or "headersType" not in tree[ptr]:
        raise ValueError("No header defined")

    headers = tree[ptr]["headers"]
    types = tree[ptr]["headersType"]

    for i, col_name in enumerate(headers):
        if col_name in buffer:
            BUFFER_VAL = buffer[col_name]
            expected_type = types[i]
            actual_type = _get_type_name(BUFFER_VAL)
            
            if expected_type in ["integer", "number"]: expected_type = "integer"
            if expected_type in ["string", "text"]: expected_type = "string"
            if expected_type in ["boolean"]: expected_type = "boolean"

            if actual_type != expected_type:
                raise TypeError(
                    f"Incorrect '{col_name}'. "
                    f"Expected: {expected_type}, Got: {actual_type}"
                )

    if "rows" not in tree[ptr]:
        tree[ptr]["rows"] = []

    row_data = {}
    for col in headers:
        row_data[col] = buffer.get(col, None)

    tree[ptr]["rows"].append(row_data)
    buffer.clear()

def getItem(tree: dict, ptr: str, target_col: str, cond_col: str, op_str: str, cond_val: str) -> list:
    results = []
    
    # Si l'operador no existeix, cancel·lem
    if op_str not in OPERATORS:
        print(f"Error: Operador '{op_str}' no reconegut.")
        return results
        
    op_func = OPERATORS[op_str]

    if "rows" in tree[ptr]:
        for row in tree[ptr]["rows"]:
            val_actual = row.get(cond_col)
            
            # Apliquem el casting automàtic al valor de cerca segons el tipus real
            # (Si el valor de la cel·la és int, convertim el cond_val a int per poder comparar)
            try:
                if isinstance(val_actual, int):
                    c_val = int(cond_val)
                elif isinstance(val_actual, float):
                    c_val = float(cond_val)
                else:
                    c_val = cond_val
            except ValueError:
                c_val = cond_val

            if val_actual is not None and op_func(val_actual, c_val):
                results.append(row.get(target_col))
                
    return results
