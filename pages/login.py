
from utils.screenshot import takeScreenshot


class login:
    def __init__(self, page):
       self.page = page
       
       self.cookieAccept = page.locator('//button[contains(., "Accept all")]')
       self.loginHover = page.locator('(//span[text()="Log in"])[2]')
       self.loginButton = page.locator('(//button[@class="sf-button"])[2]')
       self.email = page.locator('//input[@type="email"]')
       self.password = page.locator('//input[@type="password"]')
       self.submitBtn = page.locator('//input[@id="btn_login"]')
       self.yourDetails = page.locator('//a[contains(., "jouw gegevens")]')
       
#    def loginToApp(self):
#        self.cookieAccept.wait_for(state="visible")
#        self.cookieAccept.click()
#        self.loginHover.hover()
#        self.loginButton.click()
#        self.email.fill("sandhyajjtesting@gmail.com")
#        self.password.fill("testing@1234")
#        self.page.wait_for_load_state("networkidle")
#        self.submitBtn.click(force=True)
#        takeScreenshot(self.page, self.yourDetails, "login")
    #    self.page.wait_for_timeout(3000)
       
    def loginToApp(self):
        # Wait for and accept cookie banner
        self.cookieAccept.wait_for(state="visible")
        self.cookieAccept.click()

        # Hover and click login
        self.loginHover.hover()
        self.loginButton.click()

        # Fill in credentials
        self.email.fill("sandhyajjtesting@gmail.com")
        self.password.fill("testing@1234")

#        self.page.wait_for_load_state("networkidle")

        # Submit and wait for navigation or state change
        # with self.page.expect_navigation(wait_until="load"):
        #     self.submitBtn.click(force=True)

        self.page.wait_for_load_state("networkidle")
        self.submitBtn.click(force=True)

        # Optional: wait until network is idle if next page loads async content
        self.page.wait_for_load_state("networkidle")

        # Take logged-in screenshot
        takeScreenshot(self.page, self.yourDetails, "login")