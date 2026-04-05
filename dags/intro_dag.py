from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

def hello_world():
    print("Hello World from Airflow!")

def say_hello():
    print("Say Hello Task!")

with DAG(
    dag_id="intro_dag",
    start_date=datetime(2024, 1, 1),
    schedule="@once",
    catchup=False,
) as dag:

    hello_task = PythonOperator(
        task_id="hello_task",
        python_callable=hello_world
    )

    print_date = BashOperator(
        task_id="print_date",
        bash_command="date"
    )

    say_hello_task = PythonOperator(
        task_id="say_hello",
        python_callable=say_hello
    )

    hello_task >> print_date >> say_hello_task