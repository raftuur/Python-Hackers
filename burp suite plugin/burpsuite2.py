from burp import IBurpExtender
from java.io import PrintWriter
from java.lang import RuntimeExeption

class BurpExtender(IBurpExtender):
    def registerExtenderCallbacks(self, callbacks):
        callbacks.setExtensionName("Hello Word 2")

        for x in range(1, 100):
            string = "hello" + str(x)
            callbacks.printOutput(string)
        return
