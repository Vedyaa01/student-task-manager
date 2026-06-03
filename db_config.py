import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect(
        host = 'gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
        user = '22UThWfAcd4QsU1.root',
        password = 'RyjttH7IyJcMkqHG',
        database = 'student_task_manager',
        port = 4000
    )

    return connection

# def get_database_connection():
#     connection = mysql.connector.connect(
#         host = 'localhost',
#         user = 'root',
#         password = 'Vedant@01',
#         database = 'student_task_manager'
#     )

#     return connection