from database import db

async def get_all_plans():
    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT plan_id, plan_name, plan_amount
            FROM plans
        """)
        plans = cursor.fetchall()

        return {
            "success": True,
            "plans": plans
        }

    except Exception as e:
        return {"success": False, "message": str(e)}

    finally:
        cursor.close()
        connection.close()
