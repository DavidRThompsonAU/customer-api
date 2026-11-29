from fastapi import FastAPI, HTTPException

from database import get_connection
from models import Customer

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}


@app.get(
    "/customers",
    response_model=list[Customer]
)
def get_customers():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT customerid, name, city
        FROM customers
        ORDER BY customerid
    """)

    rows = cur.fetchall()

    customers = []

    for row in rows:
        customers.append(
            {
                "customer_id": row[0],
                "name": row[1],
                "city": row[2]
            }
        )

    cur.close()
    conn.close()

    return customers


@app.get(
    "/customers/{customer_id}",
     response_model=Customer
)
def get_customer(customer_id: int):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT customerid, name, city
        FROM customers
        WHERE customerid = %s
        """,
        (customer_id,)
    )

    row = cur.fetchone()

    cur.close()
    conn.close()

    if row is None:
        raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )

    return Customer(
        customer_id=row[0],
        name=row[1],
        city=row[2]
    )


@app.post("/customers")
def create_customer(customer: Customer):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO customers
        (customerid, name, city)
        VALUES (%s, %s, %s)
        """,
        (
            customer.customer_id,
            customer.name,
            customer.city
        )
    )

    conn.commit()

    cur.close()
    conn.close()

    return customer


@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: int,
    customer: Customer
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE customers
        SET name = %s,
        city = %s
        WHERE customerid = %s
        """,
        (
            customer.name,
            customer.city,
            customer_id
        )
    )

    conn.commit()

    cur.close()
    conn.close()

    return {
        "message": "Customer updated"
    }


@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM customers
        WHERE customerid = %s
        """,
        (customer_id,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return {
        "message": "Customer deleted"
    }