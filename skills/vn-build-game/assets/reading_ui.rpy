# Engineering scaffold, deliberately neutral. Adapt the complete interface to
# the work before setting project.ui_status to "designed". No visual preset is
# implied. Keep reading controls while replacing composition and presentation.

default persistent.vn_text_scale = 1.0
default persistent.vn_reduce_motion = False
default persistent.vn_save_version = 1

init -1 python:
    layout.defaults()
    if "vn_controls" not in config.overlay_screens:
        config.overlay_screens.append("vn_controls")

style default:
    size 26
    color "#eeeeee"

style button:
    padding (14, 10)
    background Solid("#242830")
    hover_background Solid("#424a58")
    insensitive_background Solid("#17191e")

style button_text:
    color "#eeeeee"
    hover_color "#ffffff"
    insensitive_color "#909090"

style vscrollbar:
    xsize 12
    base_bar Solid("#292e36")
    thumb Solid("#9099a8")
    unscrollable "hide"

style bar:
    ysize 18
    left_bar Solid("#9099a8")
    right_bar Solid("#292e36")
    thumb Solid("#eeeeee")
    thumb_offset 5

style slider is bar

screen say(who, what):
    window:
        id "window"
        background Solid("#11151aef")
        xfill True
        yalign 1.0
        padding (54, 22)
        vbox:
            spacing 10
            if who:
                text who id "who" size int(28 * persistent.vn_text_scale)
            viewport:
                ysize 215
                xfill True
                mousewheel True
                draggable False
                scrollbars "vertical"
                text what id "what" size int(28 * persistent.vn_text_scale) xmaximum 1130

screen choice(items):
    modal True
    frame:
        background Solid("#11151af2")
        padding (30, 25)
        xalign 0.5
        yalign 0.45
        viewport:
            xsize 1050
            ymaximum 480
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 12
                for item in items:
                    textbutton item.caption action item.action xfill True

screen vn_controls():
    if not main_menu:
        hbox:
            xpos 16
            ypos 12
            spacing 7
            textbutton _("History") action ShowMenu("history")
            textbutton _("Back") action Rollback()
            textbutton _("Skip read") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu("save")
            textbutton _("Load") action ShowMenu("load")
            textbutton _("Settings") action ShowMenu("preferences")

screen main_menu():
    tag menu
    add Solid("#11151a")
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 18
        text config.name xalign 0.5 size 42
        textbutton _("Start") action Start() xalign 0.5
        textbutton _("Load") action ShowMenu("load") xalign 0.5
        textbutton _("Settings") action ShowMenu("preferences") xalign 0.5
        textbutton _("Quit") action Quit(confirm=True) xalign 0.5

screen vn_menu(title):
    add Solid("#11151a")
    vbox:
        xpos 55
        ypos 35
        spacing 24
        text title size 36
        transclude
    hbox:
        xpos 55
        yalign 0.96
        spacing 18
        textbutton _("Return") action Return()
        if not main_menu:
            textbutton _("Main menu") action MainMenu()

screen save():
    tag menu
    use vn_slots(_("Save"), True)

screen load():
    tag menu
    use vn_slots(_("Load"), False)

screen vn_slots(title, saving):
    use vn_menu(title):
        hbox:
            spacing 12
            textbutton _("Auto") action FilePage("auto")
            textbutton _("Quick") action FilePage("quick")
            for page in range(1, 6):
                textbutton str(page) action FilePage(page)
        grid 3 2:
            spacing 15
            for slot in range(1, 7):
                button:
                    xsize 365
                    ysize 165
                    action (FileSave(slot) if saving else FileLoad(slot))
                    vbox:
                        # Text-only slots avoid automatically leaking CG thumbnails.
                        text _("Slot [slot]")
                        text FileTime(slot, format="%Y-%m-%d %H:%M", empty=_("Empty")) size 21
                    key "save_delete" action FileDelete(slot)

screen preferences():
    tag menu
    use vn_menu(_("Settings")):
        viewport:
            id "vn_preferences_view"
            xsize 1140
            ysize 510
            scrollbars "vertical"
            mousewheel True
            draggable True
            vbox:
                spacing 16
                hbox:
                    spacing 12
                    textbutton _("Window") action Preference("display", "window")
                    textbutton _("Fullscreen") action Preference("display", "fullscreen")
                text _("Text size")
                hbox:
                    spacing 12
                    textbutton _("Standard") action SetField(persistent, "vn_text_scale", 1.0)
                    textbutton _("Large") action SetField(persistent, "vn_text_scale", 1.25)
                    textbutton _("Larger") action SetField(persistent, "vn_text_scale", 1.5)
                text _("Text speed (zero displays instantly)")
                bar value Preference("text speed") xsize 650
                text _("Automatic advance delay")
                bar value Preference("auto-forward time") xsize 650
                textbutton _("Skip unseen text") action Preference("skip", "toggle")
                textbutton _("Skip after choices") action Preference("after choices", "toggle")
                textbutton _("Reduced motion") action ToggleField(persistent, "vn_reduce_motion")
                text _("Music")
                bar value Preference("music volume") xsize 650
                text _("Effects and ambience")
                bar value Preference("sound volume") xsize 650
                text _("Voice")
                bar value Preference("voice volume") xsize 650
                textbutton _("Mute all") action Preference("all mute", "toggle")
                text _("Keyboard: Enter/Space advance; Escape menu; Page Up rollback. Press V for self-voicing where available.") size 21 xmaximum 1080

screen history():
    tag menu
    use vn_menu(_("History")):
        viewport:
            xsize 1140
            ysize 510
            scrollbars "vertical"
            mousewheel True
            draggable True
            yinitial 1.0
            vbox:
                spacing 18
                if not _history_list:
                    text _("No dialogue has been read yet.")
                for entry in _history_list:
                    vbox:
                        if entry.who:
                            text entry.who size 23
                        text entry.what size int(26 * persistent.vn_text_scale) xmaximum 1080 substitute False

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#000000bb")
    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 30)
        background Solid("#242830")
        vbox:
            spacing 20
            text message xmaximum 850
            hbox:
                spacing 20
                textbutton _("Confirm") action yes_action
                textbutton _("Cancel") action no_action
    key "game_menu" action no_action

screen notify(message):
    zorder 100
    frame:
        xalign 0.5
        ypos 75
        padding (18, 12)
        text message
    timer 3.0 action Hide("notify")

screen input(prompt):
    window:
        yalign 1.0
        padding (55, 35)
        vbox:
            spacing 15
            text prompt
            input id "input"
