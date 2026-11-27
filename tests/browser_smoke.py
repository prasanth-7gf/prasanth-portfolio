"""Exercise the generated site at a repository subpath in desktop and mobile Chrome."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
from threading import Thread

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def check(browser, base, width):
    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme="light")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(base + "index.html")
    theme = page.get_by_role("button", name="Dark mode")
    expect(theme).to_have_attribute("aria-pressed", "false")
    theme.click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")

    # The smallest layout keeps both collection menus reachable by keyboard.
    menu = page.get_by_role("button", name="Show case studies menu")
    menu.click()
    panel = page.locator("#" + menu.get_attribute("aria-controls"))
    expect(panel).to_be_visible()
    rect = panel.bounding_box()
    assert rect["x"] >= 0 and rect["x"] + rect["width"] <= width + 1
    page.keyboard.press("Escape")
    expect(menu).to_be_focused()
    expect(panel).to_be_hidden()

    terrain = page.locator("#terrain")
    before = terrain.evaluate("(c) => c.toDataURL()")
    page.get_by_role("button", name="Plan", exact=True).click()
    assert terrain.evaluate("(c) => c.toDataURL()") != before
    page.get_by_role("link", name="Explore case studies").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    cards = page.locator(".study:visible")
    original_count = cards.count()
    assert original_count
    search = page.get_by_role("searchbox")
    for cover in page.locator("img.study-cover").all():
        expect(cover).to_be_visible()
        assert cover.evaluate("(img) => img.complete && img.naturalWidth > 0")
    first_title = cards.first.locator("h3").inner_text()
    search.fill(first_title)
    expect(cards.first).to_contain_text(first_title)
    search.fill("no-match-82940")
    expect(cards).to_have_count(0)
    page.get_by_role("button", name="Clear filters").click()
    expect(cards).to_have_count(original_count)
    category = page.get_by_role("combobox")
    category.select_option(index=1)
    assert all(card.get_attribute("data-category") == category.input_value() for card in cards.all())
    cards.first.get_by_role("link").click()
    expect(page.locator(".rail [aria-current=page]")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")

    page.get_by_role("link", name="Learning paths", exact=True).first.click()
    page.locator(".track-row").first.click()
    page.locator(".track-row").first.click()
    first_url = page.url
    page.locator(".pager a").filter(has_text="Next").click()
    page.locator(".pager a").filter(has_text="Previous").click()
    assert page.url == first_url
    page.reload()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.goto(base + "case-studies/staging-autoscaling/index.html")
    fig = page.locator("[data-walkthrough]")
    expect(fig.locator(".walk-notes li:visible")).to_contain_text("140")
    fig.get_by_role("button", name="Next diagram step").click()
    expect(fig.locator("[data-position]")).to_have_text("Step 2 of 3")
    fig.get_by_role("button", name="Previous diagram step").click()
    expect(fig.locator("[data-node].current")).to_have_attribute("data-node", "0")
    fig.get_by_role("button", name="Play walkthrough").click()
    fig.get_by_role("button", name="Pause", exact=True).click()
    if width == 390:
        fig.get_by_role("button", name="Play walkthrough").click()
        expect(fig.get_by_role("button", name="Replay walkthrough")).to_be_visible(timeout=10000)
        expect(fig.locator("[data-position]")).to_have_text("Step 3 of 3")
    page.emulate_media(reduced_motion="reduce")
    expect(fig.locator("[data-play]")).to_be_hidden()
    expect(fig.get_by_role("button", name="Previous diagram step")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if width == 320:
        static = browser.new_context(java_script_enabled=False, viewport={"width": width, "height": 900})
        reader = static.new_page()
        reader.goto(base + "learning-paths/kubernetes-delivery/interpret-cpu/index.html")
        expect(reader.locator(".walk-notes li:visible")).to_have_count(3)
        expect(reader.locator(".walk-controls")).to_be_hidden()
        static.close()
    assert not errors, errors
    context.close()


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=ROOT)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as p:
        Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/dist/"
        browser = p.chromium.launch(executable_path=shutil.which("google-chrome"))
        try:
            for width in [320, 390, 1440]:
                check(browser, base, width)
                print(f"Passed at {width}px")
        finally:
            browser.close()
            server.shutdown()
