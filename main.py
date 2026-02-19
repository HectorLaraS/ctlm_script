from datetime import datetime

"""
Detected Entry:  
2026-02-18 21:45:10 call_type: I alert_id: 900200  data_center: CTMdist  memname:   
order_id: 0test severity: V status: Not_Noticed  send_time: 20260218214510 
last_user:   last_time:   message: Ended not OK run_as: PROD_RTR  
sub_application:   application: RTR  job_name: JOB_TEST_WATCHTOWER  
host_id: gcis4paip03  alert_type: R closed_from_em:   ticket_number:   
run_counter: 00001" 
| sudo tee -a /opt/app_1/controlm_test.log
"""


##Variables 

job_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
call_type = "I"
alert_id = 0
with open("/opt/app_1/ctlm_test.log","r") as ctlm_file:
    for line in ctlm_file:
        alert_id += 1

data_center = "CTMdist"
memname = ""
order_id = "None"
severity = "V"
status = "Not_Noticed"
send_time = datetime.now().strftime("%Y%m%d%H%M%S")
last_user = "uhls10"
last_time = ""
message = "Internal TAC TEST"
run_as = "SANDBOX_TEST"
sub_application = ""
application = "SNDBX"
job_name = "JOB_TEST_WATCHTOWER"
host_id = "kcautopilotp01"
alert_type = "R"
closed_from_em = ""
ticket_number = ""
run_counter = f"{str(alert_id).rjust(5,"0")}"

new_line_v2 = f"{job_datetime} call_type: {call_type} alert_id: {alert_id} data_center: {data_center} memname: {memname} order_id: {order_id} severity: {severity} status: {status} send_time: {send_time} last_user: {last_user} last_time: {last_time} message: {message} run_as: {run_as} sub_application: {sub_application} application: {application} job_name: {job_name} host_id: {host_id} alert_type: {alert_type} closed_from_em: {closed_from_em} ticket_number: {ticket_number} run_counter: {run_counter}"

if __name__ == "__main__":
    print(new_line_v2)
    with open("/opt/app_1/ctlm_test.log","a") as ctlm_file:
        ctlm_file.write(f"{new_line_v2}\n")