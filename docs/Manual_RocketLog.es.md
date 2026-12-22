



# Rocketbot Logs
  
Módulo para enviar registros al Rocketbot Orchestrator y alertas a los correos electrónicos configurados en el proceso.  

*Read this in other languages: [English](Manual_RocketLog.md), [Português](Manual_RocketLog.pr.md), [Español](Manual_RocketLog.es.md)*
  
![banner](imgs/Banner_RocketLog.png)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Login NOC
  
Login NOC
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Ruta Archivo .ini|Ruta Archivo .ini del NOC|C:/Users/User/Desktop/archivo.ini|
|Tiempo de espera opcional (segundos)|Tiempo máximo de espera de la respuesta de Rocketbot, en segundos. Por defecto 60 segundos.|60|

### Enviar log
  
Enviar log personalizado
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Token del proceso|Token del proceso que se desea enviar el log|8YWUW8AXAV3UPNKY|
|Mensaje|Mensaje que se desea enviar|Log personalizado|
|Tiempo de espera opcional (segundos)|Tiempo máximo de espera de la respuesta de Rocketbot, en segundos. Por defecto 60 segundos.|60|

### Enviar Alerta
  
Envia un alerta al email configurado en el proceso
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Token del proceso|Token del proceso que se desea enviar la alerta|8YWUW8AXAV3UPNKY|
|Mensaje de alerta|Mensaje que se desea enviar en la alerta|Alerta!|
|Tiempo de espera opcional (segundos)|Tiempo máximo de espera de la respuesta de Rocketbot, en segundos. Por defecto 60 segundos.|60|
