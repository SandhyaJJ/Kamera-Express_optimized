from utils.screenshot import takeScreenshot

class inspiration:
    def __init__(self, page):
        self.page = page
        self.inspirationHover = page.locator('//a[@href="#Inspiratie-tab"]')
        
        # 1. Nature Photography
        self.naturePhtgrphy = page.locator('//a[@href="#natuurfotografie"]')
        self.landscapePhtgphy = page.locator('//a[text()="Landschapsfotografie"]')
        self.landscapeResults = page.locator('//h1[contains(text(),"Landschapsfotografie")]')
        
        # 2. City Photograpy
        self.CityPhtgrphy = page.locator('//a[@href="#stadsfotografie"]')
        self.UrbanPhtgrphy = page.locator('//a[text()="Urban fotografie"]')
        self.UrbanPhtgrphyResults = page.locator('//h1[contains(text(),"Urban fotografie")]')
        
        # 3. Model Photograpy
        self.ModelPhtgrphy = page.locator('//a[@href="#modelfotografie"]')
        self.PortraitPhtgrphy = page.locator('//a[text()="Portretfotografie"]')
        self.PortraitPhtgrphyResults = page.locator('//h1[contains(text(),"Portretfotografie")]')
        
        # 4. Action Photograpy
        self.ActionPhtgrphy = page.locator('//a[@href="#actiefotografie"]')
        self.SportsPhtgrphy = page.locator('//a[text()="Sportfotografie"]')
        self.SportsPhtgrphyResults = page.locator('//h1[contains(text(),"Sportfotografie")]')
        
        # 5. Reportage Photograpy
        self.ReportagePhtgrphy = page.locator('//a[@href="#reportagefotografie"]')
        self.EventPhtgrphy = page.locator('//a[text()="Eventfotografie"]')
        self.EventPhtgrphyResults = page.locator('//h1[contains(text(),"Eventfotografie")]')
        
        # 6. Studio Photograpy
        self.StudioPhtgrphy = page.locator('//a[@href="#studiofotografie"]')
        self.FoodPhtgrphy = page.locator('//a[text()="Foodfotografie"]')
        self.FoodPhtgrphyResults = page.locator('//h1[contains(text(),"Foodfotografie")]')
        
        # 7. Videograpy
        self.Videogrphy = page.locator('//a[@href="#videografie"]')
        self.Vlogging = page.locator('//a[text()="Vloggen"]')
        self.VloggingResults = page.locator('//h1[contains(text(),"Vloggen")]')
        
        # 8. Techniques
        self.Techniques = page.locator('//a[@href="#technieken"]')
        self.DroneTechn = page.locator('//a[text()="Drone fotografie"]')
        self.DroneTechnResults = page.locator('//h1[contains(text(),"Drone fotografie")]')
        
        
    def clickInsprtAllSubMenu(self,account_url):
        lstInsprtnSubMenu = [self.naturePhtgrphy, self.CityPhtgrphy, self.ModelPhtgrphy, self.ActionPhtgrphy, self.ReportagePhtgrphy, self.StudioPhtgrphy, self.Videogrphy, self.Techniques]
        lstInsprtnMenuToClick = [self.landscapePhtgphy, self.UrbanPhtgrphy, self.PortraitPhtgrphy, self.SportsPhtgrphy, self.EventPhtgrphy, self.FoodPhtgrphy, self.Vlogging, self.DroneTechn]    
        lstInsprtnExpScrns = [self.landscapeResults, self.UrbanPhtgrphyResults, self.PortraitPhtgrphyResults, self.SportsPhtgrphyResults, self.EventPhtgrphyResults, self.FoodPhtgrphyResults, self.VloggingResults, self.DroneTechnResults]
        lstInsprtnExpScrnsNames = ["landscapeResults", "UrbanPhtgrphyResults", "PortraitPhtgrphyResults", "SportsPhtgrphyResults", "EventPhtgrphyResults", "FoodPhtgrphyResults", "VloggingResults", "DroneTechnResults"]
        
        def click_and_capture(subInsprtn, targetInsprtn, expScnInsprtn, expScnNameInsprtn):
            # self.page.locator("#loadSpinner").wait_for(state="hidden")
            # self.page.wait_for_timeout(2000)
            self.inspirationHover.hover()
            subInsprtn.hover()
            targetInsprtn.click()
            
            # self.page.wait_for_timeout(3000)
            # self.page.locator("#loadSpinner").wait_for(state="hidden")
            
            self.page.wait_for_load_state("load")
            takeScreenshot(self.page, expScnInsprtn, f"Insprt-{expScnNameInsprtn}")
            
            # self.page.wait_for_timeout(2000)
            # self.page.locator("#loadSpinner").wait_for(state="hidden")
            # self.page.go_back()
            self.page.goto(account_url, wait_until="load")
            self.page.wait_for_load_state("load")
        
            for subInsprtn, targetInsprtn, expScnInsprtn, expScnNameInsprtn in zip(lstInsprtnSubMenu, lstInsprtnMenuToClick, lstInsprtnExpScrns, lstInsprtnExpScrnsNames):    
                click_and_capture()    
    
        