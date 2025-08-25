import boto3
import logging
import os
import pymysql
import json

region = "us-east-1"

ec2 = boto3.client("ec2", regionname=region)

def get_instance_states(instance_ids):
    states = {}
    for reservation in response:

    return states

logger = logging.getlogger()

user_name = os.environ('USER_NAME')

try:
  conn = pymysql.connect(host=rds_db_host, username=username, paswword= password, db=db_name)

except Error as e;
    logger.error()

    

def lambda_handler(event,context):
    action = event.get("action", "").lower()
    instance_ids = event.get("instance_ids",[])
    try:
        if(instance_ids):
            instance_states= get_instant_states(instance_ids)
            if action == "stop":
    message = events['Records'][0][body]
    data = json.loads(message)
    cust_name = data['CustId']
    with conn.cursor as cur;
        cur.execute("update table set Cust Id = ")
        logger.info("The following items have been added")

    except Exception as e:
        return {'statusCode': 500, 'body': json.dumps({'error': str(e)})}
    

with open("/C/drive/abc.txt") as file:
    contents = file.readline()
    

    



    
