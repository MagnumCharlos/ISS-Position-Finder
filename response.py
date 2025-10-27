import json
import requests
import matplotlib.pyplot as plt
from scipy import stats
import time


latlist = []
longlist = []

for i in range(0, 480):


    response = requests.get("https://api.wheretheiss.at/v1/satellites/25544") 
    #print(response.json())

    x = response.json()

    #print(x)


    text = json.dumps(x, sort_keys=True, indent=4) 
    wjdata = json.loads(text)
    #print("lat:", wjdata["latitude"], "long:", wjdata["longitude"])


    latlist.append(wjdata["latitude"])
    longlist.append(wjdata["longitude"])
    time.sleep(1)
    print(latlist, longlist)

slope, intercept, r, p, std_err = stats.linregress(latlist, longlist)

def myfunc(latlist):
  return slope * latlist + intercept

mymodel = list(map(myfunc, latlist))

plt.scatter(latlist, longlist)
plt.plot(latlist, mymodel)
plt.show() 