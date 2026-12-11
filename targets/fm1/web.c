/* OpenVALive FM-1 - the app's own exports for the browser emulator's page (app.h APP_WEB; fm1-base web/emu/emu_web.c
 * includes this file, in the same unit as the app).
 *
 * The dev sounds of the sound lab (va/tools/sound_lab, va/app/src/dev_sounds.c): factory sounds changed without a new
 * firmware. The page (web/emu/app.js, app_worklet.js) sends each changed parameter, then applies them. Built only
 * with OLS_DEV_SOUNDS (fm1.toml web_cflags): the FM-1's own firmware has none of it. */
#ifdef OLS_DEV_SOUNDS
/* one parameter of a factory sound (synth sounds from 0, drum kits from 192); value < 0: the factory value again */
__attribute__((used, visibility("default"))) void web_dev_sound(uint32_t sound, uint32_t id, float value)
{
    app_dev_sound(sound, (uint16_t)id, value);
}
/* a sound's changes forgotten, or every sound's (-1) */
__attribute__((used, visibility("default"))) void web_dev_forget(int32_t sound)
{
    app_dev_forget(sound);
}
/* the changed sounds loaded again where they play (the tracks, A): how many lines took one */
__attribute__((used, visibility("default"))) int32_t web_dev_apply(void)
{
    return app_dev_apply();
}
#endif
