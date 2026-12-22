import configparser
import json
import math

import requests

global token
global instance_
global server_


DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta


def to_seconds(value, default):
    
    if value in (None, ""):
        return default
    
    try:
        value = float(value)
    except (ValueError):
        raise Exception("The timeout must be a number of seconds.")
    
    if not math.isfinite(value) or value <= 0:
        raise Exception("The timeout must be a positive number of seconds.")
    return value


def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to RocketLog within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"RocketLog did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with RocketLog: {e}")



module = GetParams('module')

if module == 'Login':
    ruta_ = GetParams("ruta_")
    timeout= (DEFAULT_CONNECT_TIMEOUT, to_seconds(GetParams('timeout'), DEFAULT_READ_TIMEOUT))

    config = configparser.ConfigParser()
    config.read(ruta_)
    email_ = config.get('USER', 'user')
    pass_ = config.get('USER', 'password')
    instance_ = config.get('USER', 'key')
    try:
        apikey_ = config.get('USER', 'apiKey')
    except:
        apikey_ = ""
    server_ = config.get('NOC', 'server')

    try:
        if apikey_ != "":
            token = apikey_
        else: 
            data = {'email': email_, 'password': pass_}
            res = request('POST', server_ + '/api/auth/login', timeout=timeout, data=data,
                          headers={'content-type': 'application/x-www-form-urlencoded'})
    
            if res.status_code == 200:
                res = res.json()
                if res['success']:
                    token = res['data']
                else:
                    raise Exception(res['message'])
            else:
                raise Exception(res.json()['message'])

    except Exception as e:
        PrintException()
        raise e

if module == 'SendLog':
    token_ = GetParams('token')
    log_ = GetParams('log_')
    timeout= (DEFAULT_CONNECT_TIMEOUT, to_seconds(GetParams('timeout'), DEFAULT_READ_TIMEOUT))

    if not token_ or not log_:
        raise Exception('Missing Data')

    try:
        data = {'processToken': token_, 'key': instance_, 'log': log_}
        res = request('POST', server_ + '/api/rocketbot/log', timeout=timeout, data=data,
                      headers={'content-type': 'application/x-www-form-urlencoded', 'Authorization': 'Bearer ' + token})
        tmp = res.json()
        if res.status_code != 200:
            raise Exception(tmp['message'])
    except Exception as e:
        PrintException()
        raise e

if module == 'SendAlert':
    token_ = GetParams('token')
    log_ = GetParams('log_')
    timeout= (DEFAULT_CONNECT_TIMEOUT, to_seconds(GetParams('timeout'), DEFAULT_READ_TIMEOUT))

    if not token_ or not log_:
        raise Exception('Missing Data')

    try:
        data = {'processToken': token_, 'message': log_}
        res = request('POST', server_ + '/api/rocketbot/alert', timeout=timeout, data=data,
                      headers={'content-type': 'application/x-www-form-urlencoded', 'Authorization': 'Bearer ' + token})
        tmp = res.json()
        if res.status_code != 200:
            raise Exception(tmp['message'])
    except Exception as e:
        PrintException()
        raise e
