import pytest

def test_one():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://demoapps.qspiders.com/ui/frames/nested?sublist=1")
    time.sleep(5)
    driver.close()

def test_two():
    import time
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.get("https://www.uber.com/in/en/ride/?ad_id=728949488638&adg_id=143634984230&campaign_id=17954041642&cre=728949488638&dev=c&dev_m=&fi_id=&gad_campaignid=17954041642&gad_source=1&gbraid=0AAAAADiA3jp1OR-Qwq_sDOuw9VRI5QgIb&gclid=CjwKCAiAu67KBhAkEiwAY0jAlXq2BB8L7KygFecfrmD0lldB3xf5Bs-uoeQTMXKBEHfep-hX2tVxhhoCGDcQAvD_BwE&gclsrc=aw.ds&kw=uber&kwid=kwd-12633382&match=b&net=g&placement=&tar=&utm_campaign=CM2197857-search-google-brand_77_-99_IN-National_r_web_acq_cpc_en_T1_Generic_BM_uber_kwd-12633382_728949488638_143634984230_b_c&utm_source=AdWords_Brand")
    time.sleep(5)
    driver.close()

