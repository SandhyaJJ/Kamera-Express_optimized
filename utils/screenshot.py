from datetime import datetime


class takeScreenshot:
    def __init__(self, page, element, modName):
        # def __init__(self, page, modName):
        self.page = page
        self.element = element
        self.page.wait_for_timeout(2000)
        self.element.wait_for(state="visible")
        self.modName = modName
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.page.screenshot(path=f"testResults//{timestamp}_{modName}.png")