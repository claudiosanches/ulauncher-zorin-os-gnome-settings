import logging
import shutil
import subprocess

from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.action.HideWindowAction import HideWindowAction
from ulauncher.api.shared.event import KeywordQueryEvent

logger = logging.getLogger(__name__)

GNOME_CONTROL_CENTER = "gnome-control-center"


class GnomeSettings(Extension):
    """Ulauncher extension for opening GNOME Settings panels."""

    def __init__(self):
        logger.info("Loading GNOME Settings extension")
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())


class KeywordQueryEventListener(EventListener):
    """Handle keyword matches from the extension preferences."""

    def on_event(self, event, extension):
        keyword = event.get_keyword()
        setting = self._find_setting_by_keyword(keyword, extension.preferences)

        if setting is None:
            logger.warning("No GNOME Settings panel found for keyword: %s", keyword)
            return None

        try:
            subprocess.Popen([GNOME_CONTROL_CENTER, setting])
        except OSError:
            logger.exception("Failed to open GNOME Settings panel: %s", setting)
            return None

        return HideWindowAction()

    @staticmethod
    def _find_setting_by_keyword(keyword, preferences):
        for setting, preference_keyword in preferences.items():
            if preference_keyword == keyword:
                return setting

        return None


def main():
    if not shutil.which(GNOME_CONTROL_CENTER):
        logger.error("%s not found", GNOME_CONTROL_CENTER)
        return

    GnomeSettings().run()


if __name__ == "__main__":
    main()
