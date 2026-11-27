response_time_ms =[1000,2000,4000]

def mil_sec(time):
    return time/1000

response_in_secs=list(map(mil_sec,response_time_ms))
print(response_in_secs)

responce-sec =list(map(lambda x:x/1000,response_time_ms))