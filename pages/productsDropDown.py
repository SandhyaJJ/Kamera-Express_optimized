from utils.screenshot import takeScreenshot

class products:
    def __init__(self, page):
        self.page = page
        self.productsHover = page.locator('(//a[@class="dropdown-btn"])[1]')
        
        # 1. Cameras
        self.cameras = page.locator('//a[@href="#foto"]')
        self.subCameras = page.locator('//a[@id="fotocamera"]')
        self.allCameras = page.locator('//a[contains(text(),"Alle camera")]')
        
        # 2. Objectives
        self.objectives = page.locator('(//a[contains(., "Objectieven")])[1]')
        self.subObjs = page.locator('(//a[contains(., "Objectieven")])[2]')
        self.allObjs = page.locator('//h1[contains(., "Objectieven")]')
        
        # 3. Tripods
        self.tripods = page.locator('(//a[contains(., "Statieven")])[1]')
        self.subTripods = page.locator('(//a[contains(., "Statieven")])[2]')
        self.allTripods = page.locator('//h1[contains(., "Statieven")]')
        
        # 4. Video Cameras
        self.videoCameras = page.locator('(//a[contains(., "Videocamera")])[1]')
        self.subVC = page.locator('(//a[contains(., "Videocamera")])[2]')
        self.allVC = page.locator('//h1[contains(., "Videocamera")]')
        
        # 5. Bags
        self.bags = page.locator('(//a[contains(., "Tassen")])[1]')
        self.cb = page.locator('(//a[contains(., "Cameratassen & koffers")])[1]')
        self.allcb = page.locator('//h1[contains(., "Tassen")]')
        
        # 6. Studio
        self.studio = page.locator('(//a[contains(., "Studio")])[1]')
        self.fAndcl = page.locator('//a[contains(., "Flitsers & continu verlichting")]')
        self.allfAndcl = page.locator('//h1[contains(., "Flitsers & continu verlichting")]')
        
        # 7. Image Editing
        self.imageEditing = page.locator('(//a[contains(., "Beeldbewerking")])[1]')
        self.esAndh = page.locator('(//a[contains(., "Bewerkingssoftware & hardware")])[1]')
        self.allesAndh = page.locator('//h1[contains(., "Bewerkingssoftware & hardware")]')
        
        # 8. Audio & Television
        self.audioAndTelevision = page.locator('(//a[contains(., "Audio & televisie")])[1]')
        self.mp = page.locator('(//a[text()="Microfoons"])[2]')
        self.allmp = page.locator('//h1[contains(., "Microfoons")]')
        
        # 9. Binoculars, Scopes & Accessories
        self.bsAnda = page.locator('(//a[contains(., "Verrekijkers, scopes & accessoires")])[1]')
        self.bAnds = page.locator('(//a[text()="Verrekijkers & scopes"])[1]')
        self.allbAnds = page.locator('//h1[contains(., "Verrekijkers & scopes")]')
        
        # 10. Accessories
        self.accessories = page.locator('(//a[contains(., "Accessoires")])[1]')
        self.mAndc = page.locator('(//a[text()="Onderhoud & reiniging"])[1]')
        self.allmAndc = page.locator('//h1[contains(., "Onderhoud & reiniging")]')
        
        # 11. Outlet
        self.outlet = page.locator('(//a[contains(., "Outlet")])[1]')
        self.op = page.locator('(//a[text()="Outlet producten"])[1]')
        self.allop = page.locator('//h1[contains(., "Outlet")]')
        
        # 12. Second hand
        self.secondHand = page.locator('(//a[contains(., "Tweedehands")])[1]')
        self.shc = page.locator('(//a[contains(text(),"Tweedehands camera")])[1]')
        self.allshc = page.locator('//h1[contains(., "Tweedehands camera")]')
        
        # 13. Actions
        self.actionsPrd = page.locator('(//a[@href="acties"])[1]')
        self.allActions = page.locator('//strong[contains(., "Acties")]')
      
    
    def clickProductsAllSubMenu(self, account_url):
        lstSubMenu = [self.cameras, self.objectives, self.tripods, self.videoCameras, self.bags, self.studio, self.imageEditing, self.audioAndTelevision, self.bsAnda, self.accessories, self.outlet, self.secondHand]
        lstMenuToClick = [self.subCameras, self.subObjs, self.subTripods, self.subVC, self.cb, self.fAndcl, self.esAndh, self.mp, self.bAnds, self.mAndc, self.op, self.shc]    
        lstExpScrns = [self.allCameras, self.allObjs, self.allTripods, self.allVC, self.allcb, self.allfAndcl, self.allesAndh, self.allmp, self.allbAnds, self.allmAndc, self.allop, self.allshc]
        lstExpScrnsNames = ["allCameras", "allObjs", "allTripods", "allVC", "allcb", "allfAndcl", "allesAndh", "allmp", "allbAnds", "allmAndc", "allop", "allshc"]
         
        def click_and_capture(self, account_url, sub, target, expScn, expScnName): 
            # self.page.locator("#loadingSpinner").wait_for(state="hidden")
            # self.page.wait_for_timeout(3000)
            self.productsHover.hover()
            sub.hover()
            target.click()
            
            # self.page.wait_for_timeout(3000)
            # self.page.locator("#loadingSpinner").wait_for(state="hidden")
            
            self.page.load_for_load_state("load")
            
            takeScreenshot(self.page, expScn, f"products-{expScnName}")
            
            # self.page.wait_for_timeout(2000)
            # self.page.locator("#loadingSpinner").wait_for(state="hidden")
            self.page.goto(account_url, load_until="load")
            self.page.load_for_load_state("load")
            
            for sub, target, expScn, expScnName in zip(lstSubMenu, lstMenuToClick, lstExpScrns, lstExpScrnsNames):
                click_and_capture(account_url)
            
    # 13. Actions    
    def actionsPrdcts(self, account_url):
        # self.productsHover.wait_for(state="visible")
        self.productsHover.hover()
        self.actionsPrd.click()
        # self.page.wait_for_timeout(3000)
        # self.page.wait_for_load_state("networkidle")
        
        self.page.load.state("load")
        takeScreenshot(self.page, self.allActions, "products-allActions")
        # self.page.go_back()  
        self.page.goto(account_url, load_until="load")
        self.page.load.state("load")