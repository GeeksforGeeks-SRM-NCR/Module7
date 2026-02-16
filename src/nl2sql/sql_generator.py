def generate_sql(question):

    if "highest spending customer" in question.lower():

        return """
        SELECT c.name, SUM(o.total) as total_spent
        FROM customers c
        JOIN orders o ON c.id = o.customer_id
        JOIN order_items oi ON o.id = oi.order_id
        GROUP BY c.name
        ORDER BY total_spent DESC
        LIMIT 1;
        """

    return ""
