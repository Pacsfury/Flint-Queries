import re
import operations.functions as f

database: dict = {}
pointer: str = ""

def query(func: str, args: list):
    global pointer
    match func:
        case "CREATE":
            f.newTable(args[0].strip(), database)
        case "HEADS":
            if len(args[0].split(",")) == len(args[2].split(",")) and args[1].strip() == "AS":
                f.writeHeader(args[0].split(","), database, pointer, args[2].split(","))
            else:
                raise SyntaxError("Incorrect header definition")
        case "GOTO":
            pointer = args[0].strip()
        case "INSERT":
            if len(args) >= 3 and args[1].strip() == "AT":
                f.insertItem(args[2].strip(), args[0].strip())
            else:
                raise SyntaxError("Incorrect insertion syntax. Use: INSERT <value> AT <column>")

        case "PUSH":
            f.pushItem(database, pointer)

        case "GET":
            try:
                where_index = args.index("WHERE")
                target_col = args[0].strip()
                cond_str = " ".join(args[where_index + 1:])
                
                match_cond = re.match(r"(\w+)\s*(==|!=|>=|<=|>|<)\s*(.+)", cond_str)
                
                if match_cond:
                    cond_col = match_cond.group(1).strip()
                    op_str = match_cond.group(2).strip()
                    cond_val = match_cond.group(3).strip()
                    
                    resultats = f.getItem(database, pointer, target_col, cond_col, op_str, cond_val)
                    print(resultats)
                else:
                    raise SyntaxError("Condition format error. Use: Column OPERATOR Value")
            except ValueError:
                raise SyntaxError("Missing WHERE keyword in GET query")
