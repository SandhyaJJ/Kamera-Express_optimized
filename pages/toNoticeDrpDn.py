from utils.screenshot import takeScreenshot

class toNotice:
    def __init__(self, page):
        self.page = page
        
        self.toNoticeHover = page.locator('//a[text()="Merken"]')
        
        # 1. Canon
        self.canon = page.locator('//a[@href="#canon"]')
        self.canonCameras = page.locator('//a[@href="canon-camera"]')
        self.canonCamerasLabel = page.locator('//h1[contains(text(),"Canon camera")]')
        
        # 2. Sony
        self.Sony = page.locator('//a[@href="#sony"]')
        self.SonyCameras = page.locator('//a[@href="sony-camera"]')
        self.SonyCamerasLabel = page.locator('//h1[contains(text(),"Sony camera")]')
        
        # 3. Nikon
        self.Nikon = page.locator('//a[@href="#nikon"]')
        self.NikonCameras = page.locator('//a[@href="nikon-camera"]')
        self.NikonCamerasLabel = page.locator('//h1[contains(text(),"Nikon camera")]')
        
        # 4. Panasonic
        self.Panasonic = page.locator('//a[@href="#panasonic"]')
        self.PanasonicCameras = page.locator('//a[@href="panasonic-camera"]')
        self.PanasonicCamerasLabel = page.locator('//h1[contains(text(),"Panasonic camera")]')
        
        # 5. Fujifilm
        self.Fujifilm = page.locator('//a[@href="#fujifilm"]')
        self.FujifilmCameras = page.locator('//a[@href="fujifilm-camera"]')
        self.FujifilmCamerasLabel = page.locator('//h1[contains(text(),"Fujifilm camera")]')
        
        # 6. Sigma
        self.Sigma = page.locator('//a[@href="#sigma"]')
        self.SigmaLenses = page.locator('//a[@href="sigma-lens"]')
        self.SigmaLensesLabel = page.locator('//h1[contains(text(),"Sigma len")]')
        
        # 7. DJI
        self.DJI = page.locator('//a[@href="#dji"]')
        self.DJIDrones = page.locator('//a[@href="dji-drone"]')
        self.DJIDronesLabel = page.locator('//h1[contains(text(),"DJI drone")]')
        
        # 8. Leica
        self.Leica = page.locator('//a[@href="#leica"]')
        self.LeicaCameras = page.locator('//a[@href="leica-camera"]')
        self.LeicaCamerasLabel = page.locator('//h1[contains(text(),"Leica camera")]')
        
        # 9. Tamron
        self.Tamron = page.locator('//a[@href="#tamron"]')
        self.TamronLenses = page.locator('//a[@href="tamron-lens"]')
        self.TamronLensesLabel = page.locator('//h1[contains(text(),"Tamron len")]')
        
        # 10. OM SYSTEM
        self.OMSystem = page.locator('//a[@href="#olympus"]')
        self.OlympusCameras = page.locator('//a[@href="olympus-camera"]')
        self.OlympusCamerasLabel = page.locator('//h1[contains(text(),"Olympus camera")]')
        
        # 11. Epson
        self.Epson = page.locator('//a[@href="#epson"]')
        self.EpsonPrinters = page.locator('//a[@href="epson-printer"]')
        self.EpsonPrintersLabel = page.locator('//h1[contains(text(),"Epson printer")]')
        
        # 12. All Brands
        self.allBrands = page.locator('//a[@href="merken"]')
        self.allBrandsLabel = page.locator('//h2[contains(text(),"Ontdek alle merken")]')
        
    def clickNoticeAllSubMenu(self, account_url):
        lstNoticeSubMenu = [
            self.canon, self.Sony, self.Nikon, self.Panasonic,
            self.Fujifilm, self.Sigma, self.DJI, self.Leica,
            self.Tamron, self.OMSystem, self.Epson
        ]

        lstNoticeMenuToClick = [
            self.canonCameras, self.SonyCameras, self.NikonCameras,
            self.PanasonicCameras, self.FujifilmCameras, self.SigmaLenses,
            self.DJIDrones, self.LeicaCameras, self.TamronLenses,
            self.OlympusCameras, self.EpsonPrinters
        ]    

        lstNoticeExpScrns = [
            self.canonCamerasLabel, self.SonyCamerasLabel,
            self.NikonCamerasLabel, self.PanasonicCamerasLabel,
            self.FujifilmCamerasLabel, self.SigmaLensesLabel,
            self.DJIDronesLabel, self.LeicaCamerasLabel,
            self.TamronLensesLabel, self.OlympusCamerasLabel,
            self.EpsonPrintersLabel
        ]

        lstNoticeExpScrnsNames = [
            "allCanonCameras", "AllSonyCameras", "AllNikonCameras",
            "AllPanasonicCameras", "AllFujifilmCameras",
            "AllSigmaLenses", "AllDJIDrones", "AllLeicaCameras",
            "AllTamronLenses", "AllOlympusCameras",
            "AllEpsonPrinters"
        ]

        def click_and_capture(sub_notice, target_notice, label, name):
            # Hover parent element
            self.toNoticeHover.hover()

            # Hover submenu
            sub_notice.hover()

            # Click submenu item and let Playwright auto-wait if it triggers navigation
            target_notice.click()

            # Wait for the full page load
            self.page.wait_for_load_state("load")

            # Take the screenshot
            takeScreenshot(self.page, label, f"ToNotice-{name}")

            # Navigate back to account (and wait for load)
            self.page.goto(account_url, wait_until="load")
            self.page.wait_for_load_state("load")

            # Iterate through items
            for subNotice, targetNotice, expScnNotice, expScnNameNotice in zip(lstNoticeSubMenu, lstNoticeMenuToClick, lstNoticeExpScrns, lstNoticeExpScrnsNames):
                click_and_capture(subNotice, targetNotice, expScnNotice, expScnNameNotice)

    # 12. All Brands    
    def allBrandsNotice(self, account_url):
        # self.page.wait_for_timeout(3000)
        self.toNoticeHover.hover()
        self.allBrands.click()
        
        # self.page.wait_for_timeout(3000)
        self.page.wait_for_load_state("load")
        
        takeScreenshot(self.page, self.allBrandsLabel, "Notice-allActions")
        
        # self.page.wait_for_timeout(2000)
        self.page.goto(account_url, wait_until="load")
        self.page.wait_for_load_stable("networkidle")
        # self.page.wait_for_timeout(3000)