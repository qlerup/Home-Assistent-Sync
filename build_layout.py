"""Build widget.json. All card artwork, hit areas and layout choices live here."""
import json
from pathlib import Path

def node(op, box, **options):
    return dict(op=op, box=box, **options)

def rect(box, color, radius=0, **options):
    return node("rect", box, color=color, radius=radius, **options)

def text(box, value, size, **options):
    return node("text", box, text=value, size=size, **options)

def group(box, children, **options):
    return node("group", box, children=children, **options)

def hit(action, box, **options):
    return node("control", box, action=action, **options)

FULL = [0,0,1000,1000]
TRACK = "#344652"
PAPER = "$textColor"
MINT = "$accent"
GOLD = "#ffd992"

def bulb(box):
    # The globe, filament, neck and screw base scale together at both sizes.
    return group(box,[
        rect([0,0,1000,1000], "#30404a", 64),
        rect([0,0,1000,1000], "#564a35", 64, when="values.on"),
        rect([258,146,484,494], "#b7c7cf", 38),
        rect([258,146,484,494], GOLD, 38, when="values.on"),
        group(FULL,[rect([258,146,484,494], "@values.rgb", 38,when="values.rgb")],when="values.on"),
        rect([285,171,430,438], "#30404a", 34, unless="values.on"),
        rect([398,578,204,115], "#b7c7cf", 4),
        rect([398,578,204,115], GOLD, 4, when="values.on"),
        rect([405,729,190,44], PAPER, 3),
        rect([438,801,124,42], PAPER, 3),
    ])

def layout(small):
    font=14 if small else 23
    title=text([60,35,880,115],"{values.title}",13 if small else 18,bold=True,align="center",unless="settings.hideDisplayName")
    status=text([60,808,600,162],"{values.state}",font,bold=True)
    switch=[rect([718,835,220,109],TRACK,20),
            rect([718,835,220,109],MINT,20,when="values.on"),
            rect([735,849,77,81],PAPER,12,unless="values.on"),
            rect([842,849,77,81],"#172a32",12,when="values.on")]
    lamp_box = [250, 255, 500, 542]
    adjustable_box = [395, 152, 210, 230]
    def interactive_bulb(box):
        return [bulb(box), hit("power", box, feedback="pulse", when="values.controls.toggle", unless="values.offline")]
    basic=group(FULL,[*interactive_bulb(lamp_box),
                      text([60,820,880,130],"Unavailable",font,align="center",when="values.offline")],
                unless="values.adjustable")
    advanced=interactive_bulb(adjustable_box)
    rails=[
        group([55,390,890,145],[text([0,0,1000,470],"Brightness   {values.brightness}%",font),
            node("bar",[0,590,1000,320],source="values.brightness",color=MINT,track=TRACK,radius=8),hit("brightness",FULL)],when="values.controls.set_brightness"),
        group([55,552,890,140],[text([0,0,1000,500],"Colour",font),
            *[rect([i*100,580,100,350],col) for i,col in enumerate(["#ff5555","#ffad52","#e3d955","#98e563","#57e1bc","#52cbea","#6288ef","#9968ef","#cf6bea","#f06ba2"])],
            hit("hue",FULL)],when="values.controls.set_color"),
        group([55,715,890,132],[rect(FULL,TRACK,7),text([30,0,940,1000],"Warm   {values.kelvin} K   Cool",font,align="center"),hit("temperature",FULL)],when="values.controls.set_temperature")]
    light=group(FULL,[basic,group(FULL,advanced+rails,when="values.adjustable")],when="values.domain",equals="light")
    cover=group(FULL,[
        node("bar",[65,180,870,590],source="values.closedPercent",vertical=True,track="#344652",color=MINT,radius=6),
        rect([65,180,870,18],PAPER,2),
        text([700,812,245,145],"Stop",font,align="right",when="values.controls.stop_cover"),
        hit("cover",FULL),hit("stop",[680,795,280,175],when="values.controls.stop_cover")
    ],when="values.domain",equals="cover")
    other=group(FULL,[text([60,260,880,400],"{values.state} {values.unit}",font+8,bold=True),
                      group(FULL,switch,when="values.controls.toggle"),hit("power",FULL,when="values.controls.toggle"),
                      text([60,760,830,190],"Press",font,when="values.controls.press"),hit("press",FULL,when="values.controls.press"),
                      group(FULL,[text([60,760,830,190],"Activate",font),hit("activate",FULL)],when="values.domain",equals="scene")],
                unless="values.domain",oneOf=["light","cover"])
    return {"elements":[title,light,cover,other]}

def controller():
    """Package-side controls and values for the same large and small layouts."""
    attrs = "@entity.attributes."
    values = [
        ["custom", ["first", "@settings.haCustomTitle",
                    ["not", ["match", "@card.title", "Home Assistant", True, "Home Assistent Sync", True, "", True, False]]]],
        ["title", ["if", "@values.custom", "@card.title",
                   ["first", "@entity.name", "@settings.haEntityName", "@settings.entityId", "@card.title"]]],
        ["domain", ["first", "@entity.domain", "@settings.haDomain"]],
        ["state", ["first", "@entity.state", "unavailable"]],
        ["unit", ["if", "@entity.unit_of_measurement", "@entity.unit_of_measurement", ""]],
        ["on", ["eq", "@values.state", "on"]],
        ["offline", ["eq", "@values.state", "unavailable"]],
        ["controls", ["flags", "@entity.actions"]],
        ["adjustable", ["any", "@values.controls.set_color", "@values.controls.set_temperature",
                        "@values.controls.set_brightness"]],
        ["brightness", ["round", ["div", ["mul", ["first", attrs+"brightness", 0], 100], 255]]],
        ["rgb", ["rgb", attrs+"rgb_color"]],
        ["kelvin", attrs+"color_temp_kelvin"],
        ["position", ["if", ["any", "@values.offline", ["eq", "@values.state", "unknown"]], None,
                      ["clamp", ["round", attrs+"current_position"], 0, 100]]],
        ["closedPercent", ["first", ["sub", 100, "@values.position"],
                           ["match", "@values.state", "closed", 100, "open", 0, None]]]
    ]
    picker = dict(url="Home Assistant URL", token="Access token", connect="Connect", refresh="Refresh entities",
                  group="Entity type", item="Entity", empty="Enter your Home Assistant connection.",
                  unavailable="Selected entity is unavailable.")
    feedback = dict(pulseMs=260, holdMs=2000, fadeMs=240, on="Turning on", off="Turning off",
                    opening="Opening", closing="Closing")
    return dict(api=1, pc=dict(entityPicker=picker, values=values), core=dict(feedback=feedback))


def settings():
    return dict(api=1, fields=[
        dict(key="hideDisplayName", label="Hide display name", type="boolean", default=False),
        dict(key="background", label="Background color", type="color", default="#182730"),
        dict(key="textColor", label="Text color", type="color", default="#f1f6f8"),
        dict(key="accent", label="Accent color", type="color", default="#7ad8cf")
    ])


widget=dict(id="entity",name="Home Assistent Sync",kind="homeassistant",background="#182730",
            textColor="#f1f6f8",accent="#7ad8cf",sizes=["large","small"],
            studio=dict(api=2,program=controller(),settings=settings(),
                        layout={size:layout(size=="small") for size in ("large","small")}))
if __name__=="__main__":
    path=Path(__file__).with_name("widget.json")
    path.write_text(json.dumps(dict(widgetApi=1,runtime="studio-native-v1",widgets=[widget]),indent=1)+"\n",encoding="utf8",newline="\n")
