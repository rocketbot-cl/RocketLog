



# Rocketbot Logs
  
Module to send logs to Rocketbot Orchestrator and alerts to emails configured in process.  

*Read this in other languages: [English](Manual_RocketLog.md), [Português](Manual_RocketLog.pr.md), [Español](Manual_RocketLog.es.md)*
  
![banner](imgs/Banner_RocketLog.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Login NOC
  
Login NOC
|Parameters|Description|example|
| --- | --- | --- |
|Path to .ini file|Path to .ini file of NOC|C:/Users/User/Desktop/file.ini|
|Optional wait time (seconds)|Maximum wait time for a response from Rocketbot, in seconds. Default 60 seconds.|60|

### Send Log
  
Send custom log
|Parameters|Description|example|
| --- | --- | --- |
|Process Token|Process Token to send log|8YWUW8AXAV3UPNKY|
|Message|Message to send|Custom log|
|Optional wait time (seconds)|Maximum wait time for a response from Rocketbot, in seconds. Default 60 seconds.|60|

### Send Alert
  
Send an alert to the email configured in the process
|Parameters|Description|example|
| --- | --- | --- |
|Process Token|Process Token to send the alert|8YWUW8AXAV3UPNKY|
|Alert message|Message to send in the alert|Alert!|
|Optional wait time (seconds)|Maximum wait time for a response from Rocketbot, in seconds. Default 60 seconds.|60|
