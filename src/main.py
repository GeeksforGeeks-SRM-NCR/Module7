from nl2sql.sql_generator import generate_sql
from nl2sql.query_executor import run_query

def main():

    query = "Show highest spending customer"

    sql = generate_sql(query)

    print("Generated SQL:")
    print(sql)

    results = run_query(sql)

    print("\nResults:")
    print(results)

if __name__ == "__main__":
    main()
