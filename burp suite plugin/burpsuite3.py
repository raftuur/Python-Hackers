from burp import IBurpExtender

from burp import IHttpListener
from java.io import PrintWriter

HOST_FROM = "10.0.0.139"

HOST_TO = "www.pudim.com.br"

class BurpExtender(IBurpExtender, IHttpListener):
    
    def registerExtenderCallbacks(self, callbacks):
        self._helpers = callbacks.getHelpers()

        callbacks.setExtensionName("Redirect")

        self.stdout = PrintWriter(callbacks.getStdout(), True)
        self.stdout.println("Debug esta")

        callbacks.registerHttpListener(self)
        
        def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):
            self.stdout.println("Debug: else ")

            if not messageIsRequest:
                self.stdout.println("debug: Isso ")
                return
            
            httpService = messageInfo.getHttpService()
            self.stdout.print("Debug: ")
            self.stdout.println(httpService)
            self.stdout.print("Debug: no httpservice.gethost()")
            self.stdout.println(httpService.getHost())
            self.stdout.print("Debug: HOST_TO")
            self.stdout.println(HOST_TO)
            self.stdout.print("Debug: HOST_FROM")
            self.stdout.println(HOST_FROM)

            if(HOST_FROM == httpService.getHost()):
                self.stdout.println("Debug: HOST_TO e HOST_FROM sao os ")
                messageInfo.setHttpService(self._helpers.buidHttpService(HOST_TO, httpService.getPort(), httpService.getProtocal()))
                self.stdout.println("Debug: Se o HOST_FROM for ")
                self.stdout.println(httpService)