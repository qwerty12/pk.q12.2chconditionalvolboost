import xbmc
import xml.etree.ElementTree as ET

from os.path import join as path_join
from json import loads
from xbmcvfs import translatePath

class KodiPlayer(xbmc.Player):

    def __init__(self):
        super().__init__()
        self.guisettings_path = path_join(translatePath("special://userdata"), "guisettings.xml")

    def get_saved_centermixlevel(self):
        return int(ET.parse(self.guisettings_path).findtext(".//defaultvideosettings/centermixlevel"))

    def enable_volume_amp(self):
        # dumbshit way of doing it, but Kodi offers no API for directly setting this
        # on Windows, downloading the PDB and using ctypes with DbgHelp or whatever could work, but eh
        if self.get_saved_centermixlevel() > 0:
            last_used_amp = 6
            for _ in range(last_used_amp):
                xbmc.executeJSONRPC('{"jsonrpc":"2.0","method":"Input.ExecuteAction","params":{"action":"volampdown"},"id":null}')
            for _ in range(last_used_amp):
                xbmc.executeJSONRPC('{"jsonrpc":"2.0","method":"Input.ExecuteAction","params":{"action":"volampup"},"id":null}')

    def onAVStarted(self):
        xbmc.sleep(1000)

        json_query = xbmc.executeJSONRPC('{"jsonrpc": "2.0", "method": "Player.GetProperties", "params": {"properties": ["currentaudiostream"], "playerid": 1}, "id": null}')
        #xbmc.log(json_query, xbmc.LOGERROR)
        if 1 <= loads(json_query)["result"]["currentaudiostream"]["channels"] <= 2:
            self.enable_volume_amp()

if __name__ == "__main__":
    player = KodiPlayer()
    xbmc.Monitor().waitForAbort()
