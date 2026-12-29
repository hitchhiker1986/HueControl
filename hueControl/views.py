from django.shortcuts import render
import requests
import json
from hueControl.models import Bridge


# Create your views here.

def bridge(request):
    if Bridge.objects.all() is None:
        return render(request, "empty_bridge.html", {})
    else:
        return render(request, "bridge.html", {})
    if Bridge.objects.all() is not None:
        bridge = Bridge.objects.all().first()
        return render(request, 'bridge.html', {'bridge': bridge})

def discover_bridge(request):
    data = requests.get('https://discovery.meethue.com/').content.decode('utf-8')
    json_data = json.loads(data)
    bridge_ip = json_data['ip']

    payload = {
        "devicetype": "my_hue_app#debian_client",
    }
    response = requests.post(f'http://{bridge_ip}/api', json=payload)
    json_response = json.loads(response.content.decode('utf-8'))
    bridge_username = ""
    try:
        bridge_username = json_response[0]['success']['username']
    except KeyError:
        print("Something went wrong", json_response[0])
        return render(request, 'discover_failed.html', {'message': json_response})

    return render(request, 'bridge.html', {'bridge_ip': bridge_ip, 'bridge_username': bridge_username})



