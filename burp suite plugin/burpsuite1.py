from burp import IBurpExtender
from java.io import PrintWriter
from java.lang import RuntimeException

class BurpExtender(IBurpExtender):

    def registerExtenderCallbacks(self, callbacks):

        callbacks.setExtensionName("Hello Word")

        stdout = PrintWriter(callbacks.getStdout(), True)
        stderr = PrintWriter(callbacks.getStderr(), True)

        stdout.println("Aconteceu uma saida")

        stdout.println("Aconteceu uma erro")

        callbacks.issueAlert("Alertas accontecendo")

        raise RuntimeException("accontecu uma execasso")