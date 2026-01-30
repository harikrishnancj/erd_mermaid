from sqlalchemy import create_engine, inspect
import os

def generate_mermaid_erd(db_path="ecommerce.db", output_md="schema_erd.md"):
    """
    Hybrid ERD Generator: 
    - Tables in UPPERCASE (Readability)
    - Cleaned data types (Reliability/No Rendering Errors)
    - PK and FK labels (Information Density)
    """
    if not os.path.exists(db_path):
        print(f"Error: Database file '{db_path}' not found.")
        return

    engine = create_engine(f"sqlite:///{db_path}")
    inspector = inspect(engine)
    
    lines = ["erDiagram"]
    
    tables = inspector.get_table_names()
    
    for table in tables:
        # Table names in UPPERCASE for visual emphasis
        lines.append(f"\n    {table.upper()} {{")
        
        columns = inspector.get_columns(table)
        pk_cols = inspector.get_pk_constraint(table).get("constrained_columns", [])
        
        # Collect all Foreign Key columns for this table
        fk_cols = []
        for fk in inspector.get_foreign_keys(table):
            fk_cols.extend(fk["constrained_columns"])
        
        for col in columns:
            name = col["name"]
            raw_type = str(col["type"]).upper()
            
            # 1. TYPE CLEANING (The "Reliability" part)
            # Mermaid fails on types like VARCHAR(50) or DECIMAL(10,2)
            if "INT" in raw_type:
                ctype = "int"
            elif "VARCHAR" in raw_type or "TEXT" in raw_type:
                ctype = "string"
            elif "DECIMAL" in raw_type or "FLOAT" in raw_type or "NUMERIC" in raw_type:
                ctype = "float"
            elif "DATETIME" in raw_type or "DATE" in raw_type:
                ctype = "datetime"
            else:
                ctype = "value"
            
            # 2. KEY LABELS (The "Information" part)
            pk_label = " PK" if name in pk_cols else ""
            fk_label = " FK" if name in fk_cols else ""
            
            lines.append(f"        {ctype} {name}{pk_label}{fk_label}")
        
        lines.append("    }")

    # 3. RELATIONSHIPS
    for table in tables:
        fks = inspector.get_foreign_keys(table)
        for fk in fks:
            parent = fk["referred_table"].upper()
            child = table.upper()
            lines.append(f"    {parent} ||--o{{ {child} : \"references\"")

    mermaid_code = "\n".join(lines)
    
    # Save to Markdown
    markdown_content = f"# Database ER Diagram\n\n```mermaid\n{mermaid_code}\n```\n"
    with open(output_md, "w") as f:
        f.write(markdown_content)
    
    print(f"Refined Markdown schema saved to {output_md}")
    return mermaid_code

if __name__ == "__main__":
    generate_mermaid_erd()
