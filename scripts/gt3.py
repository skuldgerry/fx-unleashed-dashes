"""FX Pro instruments with authored panel artwork and self-contained SimHub formulas.

The source PNGs are small, hand-drawn or typeset instrument faces. Keep the geometry and
the visibility rules in the generator so they can be changed independently of the art.
The JSON is self-contained. No script folder goes on the user's PC.
"""
import base64
from pathlib import Path
from dashkit import Dash

HERE = Path(__file__).resolve().parent


def source(name):
    return (HERE / "bindings" / name).read_text(encoding="utf-8").rstrip()


def ignition(car):
    # Starting mid-lap must not cover the instruments. The Temerario also cranks on reset.
    speed = "4" if car == "m4" else "3"
    seconds = "2" if car in ("audi", "corvette") else "6"
    reset = source("tem/reset.js") + "\n" if car == "tem" else ""
    off = source("standby.js").replace("STOP_SPEED", speed)
    boot = (source("ignition.js").replace("// CAR", "// " + car)
            .replace("STOP_SPEED", speed).replace("BOOT_TIME", seconds)
            .replace("// RESET_LOGIC\n", reset))
    return "js:" + off, "js:" + boot


def when(condition, preview=False):
    """SimHub evaluates conditions in the car. A static preview needs an explicit choice."""
    return dict(Visible=condition, PreviewVisible=preview)


class Panel(Dash):
    def __init__(self, car, ident, name, description, *, native=False, pages=None, wide=False):
        super().__init__("gt3-iracing", ident, name, description)
        self.car = car
        self.source_credit = None
        self.page_sets = []
        self.native_background = native
        self.wide_tiles = wide
        self.pages = pages or []
        self.explicit_rates = True

    def power(self, brand, model, stop_speed=3):
        """Show the model in the garage and play this car's ignition sequence at rest."""
        off = "js:" + source("standby.js").replace("STOP_SPEED", str(stop_speed))
        self.startup(brand, model, signals=(off, self.formula("ignition.js")))

    def formula(self, name, **values):
        # Layouts can share one formula between corners. Keep the substitutions explicit.
        body = source(self.car + "/" + name)
        for key, value in values.items():
            body = body.replace("@" + key + "@", value)
        return name.rsplit(".", 1)[1] + ":" + body

    def draw(self, kind, name, box, **props):
        x, y, w, h = box
        if kind == "image":
            key = props["Image"]
            if key not in self.images:
                png = (HERE / "faces" / self.car / (key + ".png")).read_bytes()
                self.images[key] = base64.b64encode(png).decode("ascii")
        self.add(Type=kind, Name=name, X=x, Y=y, W=w, H=h, **props)


    def badge(self, name, centre, top, size, key, **options):
        """Optional local-only image in a reserved gap."""
        picture = self._logo(key, (size, size))
        if picture:
            tag, w, h = picture
            self.add(Type="image", Name=name, Image=tag, X=centre - w // 2, Y=top, W=w, H=h,
                     MaxColors=6, Block=1, _variant="logo", **options)
