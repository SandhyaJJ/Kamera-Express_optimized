from utils.screenshot import takeScreenshot

class services:
    def __init__(self, page):
        self.page = page
        self.servicesHover = page.locator('(//span[text()="Services"])[2]')
        
        # 1. Subscriptions
        self.Subscriptions = page.locator('(//a[@href="/abonnementen"])[2]')
        self.SubResult = page.locator('//h1[@class="h2"]')
        
        # 2. Academy
        self.Academy = page.locator('(//a[@href="/academy"])[2]')
        self.AcademyResult = page.locator('//h1[text()="GRATIS ONLINE ACADEMY"]')
        
        # 3. Advice
        self.Advice = page.locator('(//a[@href="/advies"])[2]')
        self.AdviceResult = page.locator('//h1[text()="Advies van onze experts"]')
        
        # 4. Community
        self.Community = page.locator('(//a[@href="/community"])[2]')
        self.CommunityResult = page.locator('//h1[text()="Sluit je aan bij de Kamera Express Community"]')
        
        # 5. Digitize
        self.Digitize = page.locator('(//a[@href="/digitaliseren"])[2]')
        self.DigitizeResult = page.locator('//h1[text()="Digitaliseer je foto’s, negatieven, dia’s en videobanden"]')
        
        # 6. Photo service
        self.PhotoService = page.locator('(//a[@href="/fotoservice"])[2]')
        self.PhotoServiceResult = page.locator('//h1[text()="Fotoservices – jouw beelden professioneel tot leven gebracht"]')
        
        # 7. Trade in
        self.TradeIn = page.locator('(//a[@href="/inruilen"])[2]')
        self.TradeInResult = page.locator('//h1[text()="Inruilen of verkopen bij Kamera Express"]')
        
        # 8. Sensor Cleaning
        self.SensorCleaning = page.locator('(//a[@href="/sensor-cleaning"])[2]')
        self.SensorCleaningResult = page.locator('//h1[text()="Sensor cleaning"]')
        
        # 9. Rental
        self.Rental = page.locator('(//a[@href="/budgetcam-rental"])[2]')
        self.RentalResult = page.locator('//h1[contains(text(),"Kamera Express Rental")]')
        
        # 10. Insure
        self.Insure = page.locator('(//a[@href="/careplan"])[2]')
        self.InsureResult = page.locator('//h1[@class="h2"]')
        
        # 11. Commercial
        self.Commercial = page.locator('(//a[@href="/zakelijk"])[2]')
        self.CommercialResult = page.locator('//h1[text()="Zaken doen met Kamera Express"]')  
        
    def clickServices(self, products_Cameras):
        lstSubMenus = [self.Subscriptions, self.Academy, self.Advice, self.Community, self.Digitize, self.PhotoService, self.TradeIn, self.SensorCleaning, self.Rental, self.Insure, self.Commercial]
        lstResults = [self.SubResult, self.AcademyResult, self.AdviceResult, self.CommunityResult, self.DigitizeResult, self.PhotoServiceResult, self.TradeInResult, self.SensorCleaningResult, self.RentalResult, self.InsureResult, self.CommercialResult]
        lstScrnName = ["Subscriptions", "AcademyResult", "AdviceResult", "CommunityResult", "DigitizeResult", "PhotoServiceResult", "TradeInResult", "SensorCleaningResult", "RentalResult", "InsureResult", "CommercialResult"]
        
        def click_and_capture(self, subMenuServices, resultsServices, resultScrnName):
            # self.page.wait_for_timeout(1000)
            # self.page.locator("#loadingSpinner").wait_for(state="hidden")
            self.page.goto(products_Cameras)
            self.page.wait_for_url(products_Cameras)    
            
            self.page.wait_for_load_state("load")
            # self.page.wait_for_timeout(3000)
            self.servicesHover.hover()
            subMenuServices.click()
            
            self.page.wait_for_load_state("load")
            # self.page.wait_for_timeout(3000)
            
            # self.page.locator("#loadingSpinner").wait_for(state="hidden")
            takeScreenshot(self.page, resultsServices, f"Services-{resultScrnName}")
            # self.page.wait_for_timeout(2000)
            
            for subMenuServices, resultsServices, resultScrnName in zip(lstSubMenus, lstResults, lstScrnName):
                click_and_capture()