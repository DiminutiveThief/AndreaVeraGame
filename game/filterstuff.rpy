transform vera_spot:
    xalign 0.1
    yalign 1.0

transform vera_car:
    xalign 0.9
    yalign 1.0

transform andrea_shotgun:
    xalign 0.8
    yalign 1.0

transform andrea_car:
    xalign -0.1
    xzoom -1.0
    yalign 1.0
transform night_filters(bright, tintColor):
    matrixcolor BrightnessMatrix(bright) * TintMatrix(tintColor)

transform night_filter:
    matrixcolor BrightnessMatrix(-0.1) * TintMatrix ("#7C8587")
transform alt_hotel:
    matrixcolor BrightnessMatrix(-0.13) * TintMatrix ("#eac0c0")

transform neighborhood_filter:
    matrixcolor BrightnessMatrix(-0.1) * TintMatrix ("#849eae")

transform night_filter_less:
    matrixcolor BrightnessMatrix(-0.1) * TintMatrix ("#c0c8c9")
transform fade_in:
    alpha 0.0
    linear 0.5 alpha 1.0
define moving_out_left= MoveTransition(0.8, leave=offscreenleft)
define moving_out_right= MoveTransition(0.8, leave=offscreenright)
define moveinoutdissolve = ComposeTransition(Dissolve(0.7), before=moving_out_left, after=moving_out_right)
transform sprite_jump:
   
    easein 0.15 yoffset -35  
    
    easeout 0.15 yoffset 0  

define blood_fade = ImageDissolve("images/VFX/blood_splatter_teset.png", 2, ramplen=12, timewarp=9)
define blood_fade2 = ImageDissolve("images/VFX/blood_splatter_teset2.png", 4, ramplen=14, timewarp=9)
define blood_fade3 = ImageDissolve("images/VFX/blood_splatter_teset3.png", 4, ramplen=16, timewarp=9)
define blood_combo= ComposeTransition(blood_fade, blood_fade2, blood_fade3)
image custom_blood = "images/VFX/bloodcustom.png"
transform splat_on:
    alpha 0.0
    zoom 1.2
    easein 0.4 alpha 1.0 zoom 1.0 # Quickly burst onto screen
transform wave:
    blur 1
    pause 0.3
    blur 2
    pause 0.3
    blur 3
    pause 0.3
    blur 2
    pause 0.3
    blur 1
    pause 0.3

    repeat 

image santa_hat = "images/VFX/santahat.png"

transform unblur(duration=6.0, start_blur=7.0):
    blur start_blur
    easein duration blur 0.0


define camp_fire_effect = "glowing_campfire_example: yalign 1.0 yoffset -150 xanchor 0.0 xpos 270 crop (0.0, 0.0, 1.0, 1.0) xysize(800, 700) alpha 0.7"