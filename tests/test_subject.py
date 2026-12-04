from mailroom import subject_is_valid

PREVIEW = "Preview: Your monthly tea box, chosen by our blenders.\n"


def test_empty_subject_fails() -> None:
    issue = "Subject: \n" + PREVIEW
    assert not subject_is_valid(issue)


def test_subject_of_exactly_50_characters_passes() -> None:
    # "Founding members: your first Steep Club box free!!" is 50 characters
    issue = "Subject: Founding members: your first Steep Club box free!!\n" + PREVIEW
    assert subject_is_valid(issue)


def test_subject_of_exactly_51_characters_fails() -> None:
    # "Founding members: your first Steep Club box free!!!" is 51 characters
    issue = "Subject: Founding members: your first Steep Club box free!!!\n" + PREVIEW
    assert not subject_is_valid(issue)


def test_issue_with_no_subject_line_fails() -> None:
    issue = PREVIEW + "Hi {{first_name}},\n"
    assert not subject_is_valid(issue)


def test_issue_01_subject_passes() -> None:
    issue = "Subject: The Steep Club opens Monday\n" + PREVIEW
    assert subject_is_valid(issue)


def test_subject_of_exactly_49_characters_passes() -> None:
    # "Founding members: your first Steep Club box free!" is 49 characters
    issue = "Subject: Founding members: your first Steep Club box free!\n" + PREVIEW
    assert subject_is_valid(issue)
