# Use 'service' to invoke operations.
import requests
import json
 
url = 'https://iam.cloud.ibm.com/identity/token'
api_key = 'MY_APIKEY'
headers = {
 'Content-Type': 'application/x-www-form-urlendcoded',
}
data = f'grant_type=urn:ibm:params:oauth:grant-type:apikey&apikey={api_key}'
response = requests.post(url, headers=headers, data=data)
 
# Bearer token to authorize requests to the REST API
bearer_token = response.json()['access_token']