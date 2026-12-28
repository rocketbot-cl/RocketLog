



# Rocketbot Logs
  
Módulo para enviar registros ao Rocketbot Orchestrator e alertas para os e-mails configurados no processo.  

*Read this in other languages: [English](Manual_RocketLog.md), [Português](Manual_RocketLog.pr.md), [Español](Manual_RocketLog.es.md)*
  
![banner](imgs/Banner_RocketLog.png)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### Login NOC
  
Login NOC
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Caminho para o arquivo .ini|Caminho para o arquivo .ini do NOC|C:/Users/User/Desktop/arquivo.ini|
|Tempo de espera opcional (segundos)|Tempo máximo de espera pela resposta do Rocketbot, em segundos. Padrão 60 segundos.|60|

### Enviar log
  
Enviar log personalizado
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Token do Processo|Token do Processo para enviar log|8YWUW8AXAV3UPNKY|
|Mensagem|Mensagem a enviar|Log personalizado|
|Tempo de espera opcional (segundos)|Tempo máximo de espera pela resposta do Rocketbot, em segundos. Padrão 60 segundos.|60|

### Enviar Alerta
  
Envia um alerta para o email configurado no processo
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Token do Processo|Token do Processo para enviar alerta|8YWUW8AXAV3UPNKY|
|Mensagem de alerta|Mensagem a enviar no alerta|Alerta!|
|Tempo de espera opcional (segundos)|Tempo máximo de espera pela resposta do Rocketbot, em segundos. Padrão 60 segundos.|60|
