# Original engine verification fixture; not a game-quality certification.
testsuite nvs_smoke:
    setup:
        $ _test.timeout = 5.0
        $ _test.transition_timeout = 0.05
        $ preferences.text_cps = 0
        $ persistent.vn_reduce_motion = False
        $ persistent.vn_text_scale = 1.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        if screen "main_menu":
            run Start()

    testcase literal_and_reading_controls:
        assert screen "say"
        screenshot "nvs/literal.png"
        click "Settings"
        assert screen "preferences"
        click "Larger"
        assert eval persistent.vn_text_scale == 1.5
        scroll id "vn_preferences_view" until "Reduced motion"
        click "Reduced motion"
        assert eval persistent.vn_reduce_motion
        screenshot "nvs/settings.png"
        click "Return"
        assert screen "say"
        click "History"
        assert screen "history"
        screenshot "nvs/history.png"
        click "Return"
        advance until screen "choice"
        screenshot "nvs/choice.png"
        click "Close it"
        assert eval vn_v_closed
        advance until "The room held its breath."
        screenshot "nvs/ending.png"
        advance until screen "main_menu"

    testcase other_branch:
        advance until screen "choice"
        click "Leave it open"
        assert eval not vn_v_closed
        advance until "The room held its breath."
        advance until screen "main_menu"

    testcase save_and_load:
        click "Save"
        assert screen "save"
        run FilePage(1)
        run FileSave(1, confirm=False)
        if screen "save":
            click "Return"
        advance until screen "choice"
        click "Close it"
        assert eval vn_v_closed
        click "Load"
        assert screen "load"
        run FileLoad(1, confirm=False)
        assert screen "say"
        assert eval not vn_v_closed
        advance until screen "choice"
        click "Leave it open"
        advance until "The room held its breath."
        advance until screen "main_menu"

    testcase inspect_layout:
        pause 0.5
        screenshot "nvs/debug_literal.png"
        click "Settings"
        pause 0.5
        screenshot "nvs/debug_settings.png"
        click "Return"
        advance until screen "choice"
        pause 0.5
        screenshot "nvs/debug_choice.png"

    testcase keyboard_and_rollback:
        keysym "K_ESCAPE"
        assert screen "save"
        click "Return"
        keysym "K_SPACE"
        advance until screen "choice"
        click "Close it"
        assert eval vn_v_closed
        advance until "The room held its breath."
        run Rollback()
        run Rollback()
        assert screen "choice"
        click "Leave it open"
        assert eval not vn_v_closed
        advance until "The room held its breath."
        advance until screen "main_menu"
