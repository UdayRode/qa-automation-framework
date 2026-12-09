from playwright.sync_api import Page, expect

# Alert testing
ALERTS_URL = "https://the-internet.herokuapp.com/javascript_alerts"


def test_confirm_popup_cancel(page: Page):
    page.on("dialog", lambda dialog: dialog.dismiss())   # 👈 click "Cancel"
    page.goto(ALERTS_URL)
    page.get_by_role("button", name="Click for JS Confirm").click()

    expect(page.locator("#result")).to_have_text("You clicked: Cancel")


def test_confirm_popup_ok(page: Page):
    page.on("dialog", lambda dialog: dialog.accept())   # 👈 click ok
    page.goto(ALERTS_URL)
    page.get_by_role("button", name="Click for JS Confirm").click()

    expect(page.locator("#result")).to_have_text("You clicked: Ok")

#new tab testing
WINDOWS_URL = "https://the-internet.herokuapp.com/windows"


def test_new_tab_opens(page: Page):
    page.goto(WINDOWS_URL)

    with page.expect_popup() as popup_info:          # 👂 "get ready, a new tab is coming"
        page.get_by_role("link", name="Click Here").click()

    new_tab = popup_info.value                       # 🎣 catch the new tab

    expect(new_tab).to_have_url("https://the-internet.herokuapp.com/windows/new")
    expect(new_tab.get_by_role("heading")).to_have_text("New Window")


#Iframe testing
FRAMES_URL = "https://the-internet.herokuapp.com/nested_frames"


def test_nested_frames(page: Page):
    page.goto(FRAMES_URL)

    top = page.frame_locator('frame[name="frame-top"]')        # 🚪 enter the top frame
    middle = top.frame_locator('frame[name="frame-middle"]')   # 🚪 then the middle frame inside it

    expect(middle.locator("#content")).to_have_text("MIDDLE")

# def test_nested_frames(page: Page):
#     page.goto(FRAMES_URL)

#     # top = page.frame_locator('frame[name="frame-top"]')        # 🚪 enter the top frame
#     bottom = top.frame_locator('frame[name="frame-bottom"]')   # 🚪 then the bottom frame inside it

#     expect(bottom.locator("body")).to_have_text("BOTTOM")

def test_bottom_frame(page: Page):
    page.goto(FRAMES_URL)

    bottom = page.frame_locator('frame[name="frame-bottom"]')   # 🚪 enter bottom directly

    expect(bottom.locator("body")).to_contain_text("BOTTOM")

#file upload testing

UPLOAD_URL = "https://the-internet.herokuapp.com/upload"


def test_file_upload(page: Page, tmp_path):
    file = tmp_path / "hello.txt"              # 📝 make a file path in a temp folder
    file.write_text("Hello from Playwright!")  # ✍️ put some text in it

    page.goto(UPLOAD_URL)
    page.locator("#file-upload").set_input_files(file)   # 📨 hand the file over
    page.locator("#file-submit").click()

    expect(page.get_by_role("heading")).to_have_text("File Uploaded!")
    expect(page.locator("#uploaded-files")).to_have_text("hello.txt")

#download file testing

DOWNLOAD_URL = "https://the-internet.herokuapp.com/download"


def test_file_download(page: Page, tmp_path):
    page.goto(DOWNLOAD_URL)

    with page.expect_download() as download_info:     # 👂 "a download is coming"
        page.locator(".example a").first.click()      # click the first file link

    download = download_info.value                    # 🎣 catch it
    saved_file = tmp_path / download.suggested_filename
    download.save_as(saved_file)                      # 💾 save it to the temp folder

    assert saved_file.exists()                        # ✅ the file is really there
    assert saved_file.stat().st_size > 0              # ✅ the file isn't empty