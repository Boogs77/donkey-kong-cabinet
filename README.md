# Donkey Kong arcade cabinet

A small board inside an arcade cabinet that tells Home Assistant which game is running, and shows
the artwork of that game on its web page. It runs [ESPHome](https://esphome.io/).

![Wiring diagram](docs/wiring.png)

Vector file: [`docs/wiring.svg`](docs/wiring.svg). The layout follows the style of the assembly
diagrams by [Survival Hacking](https://github.com/SurvivalHacking).

## Parts

| Part | Notes |
|---|---|
| NodeMCU (ESP8266) | connected to the cabinet PC with a USB cable, which also powers it |
| Cabinet PC | sends the name of the game being started |
| Shelly Plug S | switches the mains of the whole cabinet from Home Assistant |

No other wiring: the board has no relays or LEDs.

## Protocol

The PC writes one line to the serial port when a game starts, 9600 baud:

```
dkong;Donkey Kong (US set 1)
```

`<rom name>;<title>`, ended by CR LF. The program on the PC that sends it is not part of this
repository.

## Firmware

[`esphome/rom_dk.yaml`](esphome/rom_dk.yaml) with [`esphome/rom_art.js`](esphome/rom_art.js).

1. Copy `secrets.yaml.example` to `secrets.yaml` and fill it in.
2. Change `binary_sensor.dk_poweron` to the entity that is on when your cabinet is on.
3. Install with ESPHome.

The API is encrypted; the web page, the updates over WiFi and the fallback hotspot ask for a
password.

## Artwork

The web page loads pictures from [Arcade Database](https://adb.arcadeitalia.net) by motoschifo,
with credit on the page. The page needs internet access. No artwork is stored here; if you use the
service, read its conditions and tell its author.

Donkey Kong is a trademark of Nintendo. This is a home-made replica cabinet, not an official product.

## License

Diagram and documentation: [CERN-OHL-P-2.0](LICENSE). Code: [MIT](esphome/LICENSE).

More devices: [esphome-projects](https://github.com/Boogs77/esphome-projects).
