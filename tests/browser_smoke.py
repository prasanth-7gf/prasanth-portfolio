"""Exercise the generated site at a repository subpath in desktop and mobile Chrome."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import json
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
    page.locator('.track-row[href$="infrastructure-as-code/index.html"]').click()
    page.locator(".track-row").first.click()
    first_url = page.url
    page.locator(".pager a").filter(has_text="Next").click()
    page.locator(".pager a").filter(has_text="Previous").click()
    assert page.url == first_url
    page.reload()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.goto(base + "case-studies/staging-autoscaling/index.html")
    fig = page.locator('[data-scene="meter"]')
    fig.scroll_into_view_if_needed()
    expect(fig).to_have_class("motion-study in-view")
    expect(fig.locator("button")).to_have_count(0)
    expect(fig.locator("figcaption")).to_contain_text("140m")
    expect(fig.locator(".meter strong")).to_have_text("70%")
    needle = fig.locator(".dial i")
    assert needle.evaluate("(e) => getComputedStyle(e).animationName") == "needle"
    page.emulate_media(reduced_motion="reduce")
    assert needle.evaluate("(e) => getComputedStyle(e).animationName") == "none"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if width == 320:
        static = browser.new_context(java_script_enabled=False, viewport={"width": width, "height": 900})
        reader = static.new_page()
        reader.goto(base + "learning-paths/kubernetes-delivery/interpret-cpu/index.html")
        expect(reader.locator(".bar-row b")).to_have_text(["70%", "35%"])
        expect(reader.locator(".motion-study figcaption")).to_contain_text("140m")
        assert reader.evaluate("document.documentElement.scrollWidth <= innerWidth")
        static.close()
    assert not errors, errors
    context.close()



def check_course(browser, base, width):
    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme="light")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    home = base + "cource/kubernetes-course/"
    page.goto(home)
    expect(page.locator("[data-course-lesson]")).to_have_count(65)
    expect(page.locator("[data-course-lesson-link]")).to_have_count(65)
    expect(page.locator("[data-course-resume]")).to_have_text("Start learning")
    page.locator("[data-course-search]").fill("nginx-no-match")
    expect(page.locator("[data-course-search-status]")).to_have_text("0 matching lessons")
    page.locator("[data-course-search]").fill("Pods")
    assert page.locator("[data-course-lesson]:visible").count() < 65
    page.locator("[data-course-search]").fill("")
    page.get_by_role("link", name="Pods: run your first order tray").click()
    expect(page.get_by_role("heading", level=1)).to_have_text("Pods: run your first order tray")
    expect(page.locator("figure[data-course-diagram] svg[role=img]")).to_have_count(2)
    expect(page.locator("a[download]")).to_have_attribute("href", re.compile(r"pizza-pod\.yaml$"))
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    sidebar = page.locator("[data-course-sidebar]")
    if width < 861:
        assert not sidebar.evaluate("(element) => element.open")
        sidebar.locator("summary").press("Enter")
        assert sidebar.evaluate("(element) => element.open")
        sidebar.locator("summary").press("Enter")
    else:
        expect(sidebar.locator("a[aria-current=page]")).to_have_count(1)
    scene = page.locator("[data-course-diagram]").first
    scene.locator("[data-diagram-next]").press("Enter")
    expect(scene.locator("[data-diagram-caption]")).to_contain_text("Step 2 of 4")
    scene.locator("[data-diagram-back]").press("Enter")
    expect(scene.locator("[data-diagram-caption]")).to_contain_text("Step 1 of 4")
    page.get_by_role("button", name="Dark mode").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")

    if width == 1440:
        quiz = page.locator("[data-quiz]")
        quiz.locator("[data-quiz-hint]").click()
        expect(quiz.locator("[data-quiz-hint-box]")).to_be_visible()
        for index in (0, 0, 0, 1):
            quiz.get_by_role("radio").nth(index).check()
            quiz.locator("[data-quiz-check]").click()
            quiz.locator("[data-quiz-next]").click()
        # Put the reversed steps in order using the same buttons a learner uses.
        for item in ("Start the local pizza-lab cluster", "Apply the Pod manifest",
                     "Wait for the Pod to be Ready"):
            up = quiz.get_by_role("button", name=f"Move {item} up", exact=True)
            while up.is_enabled():
                rows = quiz.locator(".course-order li span").all_text_contents()
                if rows.index(item) == ("Start the local pizza-lab cluster",
                                        "Apply the Pod manifest",
                                        "Wait for the Pod to be Ready").index(item):
                    break
                up.press("Enter")
        quiz.locator("[data-quiz-check]").click()
        quiz.locator("[data-quiz-next]").click()
        expect(quiz.locator("[data-quiz-body] h3")).to_have_text("Score: 4 of 5")
        quiz.locator("[data-quiz-retry]").click()
        expect(quiz.locator("[data-quiz-body] h3")).to_have_text("Question 1 of 5")
        quiz.get_by_role("radio").nth(1).check()
        quiz.locator("[data-quiz-check]").click()
        quiz.locator("[data-quiz-next]").click()
        expect(quiz.locator("[data-quiz-body] h3")).to_have_text("Score: 5 of 5")

    page.locator("[data-course-complete]").click()
    page.reload()
    expect(page.locator("[data-course-complete]")).to_contain_text("Lesson complete")
    page.goto(home)
    expect(page.locator("[data-course-total-label]")).to_have_text("1 of 65 complete")
    expect(page.locator("[data-course-resume]")).to_have_text("Continue where you left off")
    reset = page.locator("[data-course-reset]")
    reset.locator("summary").click()
    reset.locator("[data-cancel-reset]").click()
    expect(page.locator("[data-course-total-label]")).to_have_text("1 of 65 complete")
    reset.locator("summary").click()
    reset.locator("[data-confirm-reset]").click()
    expect(page.locator("[data-course-total-label]")).to_have_text("0 of 65 complete")
    assert not errors, errors
    context.close()



def check_level(browser, base, level, lesson_count):
    context = browser.new_context(viewport={"width": 320, "height": 900}, color_scheme="dark")
    page = context.new_page()
    home = base + "cource/kubernetes-course/"
    page.goto(home)
    level_links = page.locator(f"#level-{level} [data-course-lesson-link]").evaluate_all("(links) => links.map(link => link.href)")
    assert len(level_links) == lesson_count
    for href in level_links:
        page.goto(href)
        expect(page.locator("figure[data-course-diagram] svg[role=img]")).to_have_count(2)
        count = page.locator("[data-quiz-questions]").text_content()
        assert len(json.loads(count)) == 5
        expect(page.get_by_role("heading", name="Hands-on lab")).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        for download in page.locator("a[download]").evaluate_all("(links) => links.map(link => link.href)"):
            assert page.request.get(download).ok
    page.get_by_role("link", name=f"Take the Level {level} test").click()
    quiz = page.locator("[data-quiz]")
    questions = json.loads(quiz.locator("[data-quiz-questions]").text_content())
    assert len(questions) == 12

    def answer(question, correct):
        if question["type"] == "order":
            if correct:
                for target, step in enumerate(question["steps"]):
                    up = quiz.get_by_role("button", name=f"Move {step} up", exact=True)
                    for _ in range(len(question["steps"])):
                        current = quiz.locator(".course-order li span").all_text_contents().index(step)
                        if current <= target:
                            break
                        up.press("Enter")
            # The question starts reversed, so leaving it alone is incorrect.
        else:
            number = question["answer"] if correct else (question["answer"] + 1) % len(question["options"])
            quiz.get_by_role("radio").nth(number).check()
        quiz.locator("[data-quiz-check]").click()
        quiz.locator("[data-quiz-next]").click()

    for index, question in enumerate(questions):
        answer(question, index >= 4)
    expect(quiz.locator("[data-quiz-body] h3")).to_have_text("Score: 8 of 12")
    expect(quiz.locator("[data-quiz-body]")).to_contain_text("Reach 70%")
    quiz.locator("[data-quiz-retry]").click()
    for question in questions[:4]:
        answer(question, True)
    expect(quiz.locator("[data-quiz-body] h3")).to_have_text("Score: 12 of 12")
    message = "Final badge unlocked" if level == 8 else "Next level badge unlocked"
    expect(quiz.locator("[data-quiz-body]")).to_contain_text(message)
    page.goto(home)
    expect(page.locator(f"[data-level-score=level-{level}]")).to_have_text("Best: 12/12")
    badge = "✓ Final badge unlocked" if level == 8 else "✓ Badge unlocked"
    expect(page.locator(f"[data-level-badge=level-{level}]")).to_have_text(badge)
    context.close()



def check_completion(browser, base):
    context = browser.new_context(viewport={"width": 320, "height": 900}, color_scheme="dark")
    page = context.new_page()
    home = base + "cource/kubernetes-course/"
    page.goto(base + "learning-paths/")
    page.get_by_role("link", name=re.compile("Kubernetes from the kitchen")).click()
    page.get_by_role("link", name="Final project").click()
    expect(page.locator("[data-course-diagram] svg[role=img]")).to_be_visible()
    for href in page.locator("[download]").evaluate_all("(links) => links.map(link => link.href)"):
        assert page.request.get(href).ok
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("[data-project-item=rollout]").press("Space")
    page.reload()
    expect(page.locator("[data-project-item=rollout]")).to_be_checked()
    page.get_by_role("link", name="View completion summary").click()
    expect(page.locator("[data-summary-project]")).to_have_text("1 of 4 project checks complete")
    expect(page.locator("[data-summary-print]")).to_be_hidden()
    page.evaluate("""() => {
        const criteria = JSON.parse(document.querySelector('[data-summary-criteria]').textContent);
        const scores = Object.fromEntries(criteria.tests.map(id => [id, { correct: 9, total: 12 }]));
        localStorage.setItem('portfolio.kubernetes-course.v1', JSON.stringify({
            completed: criteria.lessons, scores: { level: scores }, project: criteria.project
        }));
    }""")
    page.reload()
    expect(page.locator("[data-summary-status]")).to_contain_text("Course complete")
    expect(page.locator("[data-summary-print]")).to_be_visible()
    page.goto(home)
    page.get_by_role("link", name="kubectl cheat sheet").click()
    expect(page.get_by_role("heading", name="kubectl cheat sheet", exact=True)).to_be_visible()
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
                check_course(browser, base, width)
                print(f"Passed at {width}px")
            check_level(browser, base, 0, 7)
            check_level(browser, base, 1, 8)
            check_level(browser, base, 2, 8)
            check_level(browser, base, 3, 7)
            check_level(browser, base, 4, 8)
            check_level(browser, base, 5, 6)
            check_level(browser, base, 6, 8)
            check_level(browser, base, 7, 8)
            check_level(browser, base, 8, 5)
            check_completion(browser, base)
            print("Passed all nine level tests and completion checks")
        finally:
            browser.close()
            server.shutdown()
