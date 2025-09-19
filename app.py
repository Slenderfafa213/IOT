import requests

data = {
    'buttons': [
         {"name": "button1", "state": True},
         {"name": "button2", "state": False}
    ],
}


response = requests.post('https://mamagahdeka.app.n8n.cloud/webhook-test/3276fd35-5c8f-4016-925a-767a2b2f93e1', data=data)

print(f"text response = {response.text}")

#json = response.json()
#print(f"JSON response = {json}")

#for key in json:

   # print(f"key = {key}")
    #if isinstance(json[key], dict):
       # headers = json[key].get('headers')
        #if headers:
            #print(f"host = {headers['host']}")

          #  print(f"user-agent = {headers['user-agent']}")
           #  print(f"accept = {headers['accept']}")
           # print(f"accept-encoding = {headers['accept-encoding']}")
            #print(f"cf-ipcountry = {headers['cf-ipcountry']}")
         #   print(f"cf-ray = {headers['cf-ray']}")








