from app.content import get_project, load_articles, load_projects, load_talks


def test_projects_load_and_are_ordered():
    projects = load_projects()
    assert projects
    orders = [p.order for p in projects]
    assert orders == sorted(orders)


def test_project_slugs_are_unique():
    slugs = [p.slug for p in load_projects()]
    assert len(slugs) == len(set(slugs))


def test_every_project_has_actions():
    assert all(p.actions for p in load_projects())


def test_get_project_returns_match():
    first = load_projects()[0]
    assert get_project(first.slug) == first


def test_get_project_unknown_slug_returns_none():
    assert get_project("does-not-exist") is None


def test_articles_and_talks_load():
    assert load_articles()
    assert load_talks()