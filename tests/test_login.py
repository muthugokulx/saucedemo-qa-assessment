from playwright.sync_api import expect


def test_tc01_standard_user_logs_in(login_page, inventory_page, settings):
    login_page.login(settings.users["standard"], settings.password)

    expect(inventory_page.page).to_have_url(inventory_page.url)
    expect(inventory_page.title).to_have_text("Products")
    expect(inventory_page.item_names).to_have_count(6)


def test_tc02_locked_out_user_sees_error(login_page, inventory_page, settings):
    login_page.login(settings.users["locked_out"], settings.password)

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )
    expect(login_page.page).to_have_url(login_page.url)
    expect(inventory_page.inventory_list).to_be_hidden()


def test_tc03_wrong_password_sees_error(login_page, settings):
    login_page.login(settings.users["standard"], "wrong_password")

    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )
