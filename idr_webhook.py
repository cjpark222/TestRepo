import boto3
import json

print('Loading function')

def respond(err, res=None):
    return {
        'statusCode': '400' if err else '200',
        'body': err.message if err else res,
        'headers': {
            'Content-Type': 'application/json',
        },
    }

def mapIdrId(ruleId,alarmType):
    if ruleId == 64741:
        return "Packet_Loss_AP-Southeast-1_AWS_EKS_to_Tencent_Cloud"
    
    alarmTypeDict = {
        "nt_aws_a": "Packet_Loss_AP-Southeast-1_AZ2_To_Dx_PoP",
        "nt_aws_c": "Packet_Loss_AP-Southeast-1_AZ3_To_Dx_PoP",
        "nt_tencent_manage": "Packet_Loss_AP-Southeast-1_to_Tencent_Cloud",
        "no_alarm_type": "No_Alarm_Type"
    }
    idrId = alarmTypeDict[alarmType]
    return idrId

def lambda_handler(event, context):
    operation = event['httpMethod']
    if operation == 'GET':
        return respond(0,"THIS IS GET")
    elif operation == 'POST':
        body = event['body']
        if type(body) is dict:
            valueLabels = json.loads(body['valueLabels'])
            if valueLabels['job'] != None:
                alarmType = valueLabels['job']
            else :
                alarmType = "no_alarm_type"
            ruleId = body['ruleId']
            idrId = mapIdrId(ruleId, alarmType)
            body["incident-detection-response-identifier"] = idrId
            result = "call made from lambda test, IDR-ID is " + idrId
        if type(body) is str:
            body = json.loads(body)
            valueLabels = json.loads(body['valueLabels'])
            if valueLabels['job'] != None:
                alarmType = valueLabels['job']
            else :
                alarmType = "no_alarm_type"
            ruleId = body['ruleId']
            idrId = mapIdrId(ruleId, alarmType)
            body["incident-detection-response-identifier"] = idrId
            result = "call made from browsers, IDR-ID is " + idrId

        client = boto3.client('events')
        response = client.put_events(
        Entries=[
             {
              'Detail': json.dumps(body, indent=2),
              'DetailType': 'ams.monitoring/generic-apm', # Do not modify. This DetailType value is required.
              'Source': 'GenericAPMEvent', # Do not modify. This Source value is required.
              'EventBusName': 'XUEYAO-IDR-EVENTBUS' # Do not modify. This variable is set at the top of this code as a global variable. Change the variable value for your eventbus name at the top of this code. 
            }
                ]
                )
        print("start to present response.")
        print(response['Entries'])

        return respond(0,result)
    else:
        return respond(ValueError('Unsupported method "{}"'.format(operation)))
