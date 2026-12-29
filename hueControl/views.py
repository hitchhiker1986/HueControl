from django.shortcuts import render
import requests
import json
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from hueControl.models import Bridge


# Create your views here.

def bridge(request):

    if Bridge.objects.all().count() == 0:
        return render(request, "empty_bridge.html", {})
    else:
        bridge = Bridge.objects.all().first()
        #lights = []
        lights = json.loads(requests.get(f'http://{bridge.ip}/api/{bridge.username}/lights').content.decode('utf-8'))
        for light in lights:
            print(lights[light]['state'])
        return render(request, "bridge.html", {"bridge": bridge, "lights": lights})


def discover_bridge(request):
    data = requests.get('https://discovery.meethue.com/').content.decode('utf-8')
    json_data = json.loads(data)
    bridge_ip = json_data[0]['internalipaddress']

    payload = {
        "devicetype": "my_hue_app#debian_client",
    }
    response = requests.post(f'http://{bridge_ip}/api', json=payload)
    json_response = json.loads(response.content.decode('utf-8'))
    bridge_username = ""
    bridge = Bridge()
    bridge.ip = bridge_ip
    print(bridge_ip)
    try:
        if bridge.ip is not None:
            bridge.username = json_response[0]['success']['username']
            print(bridge.username)
            bridge.save()
            return HttpResponseRedirect('/bridge')
    except KeyError:
        print("Something went wrong", json_response[0])
        return render(request, 'discover_failed.html', {'message': json_response})

    return render(request, 'bridge.html', {'bridge_ip': bridge_ip, 'bridge_username': bridge_username})



