/* OpenVALive FM-1: the app is OpenVALive CORE's (the va/ submodule) */
#include "../../va/app/openvalive_app.c"

/* The battery as a % (the header's battery). fm1-base reads the cell through its divider (ADC channel 3, averaged);
 * the stock firmware's bars sit at 531 / 561 / 591. Until the FM-1's own curve is measured (OPTION CONTROL shows the
 * reading), the % runs straight from 515 (empty) to 612 (full). On USB or charging: the bolt. */
#define FM1_BAT_EMPTY 515
#define FM1_BAT_FULL 612
int fm1_battery(void)
{
    int32_t raw = plat_battery_raw();
    if (!raw) {
        return -1;                              /* not read yet (the browser emulator: never) */
    }
    int32_t pct = (raw - FM1_BAT_EMPTY) * 100 / (FM1_BAT_FULL - FM1_BAT_EMPTY);
    pct = pct < 0 ? 0 : (pct > 100 ? 100 : pct);
    int powered = plat_battery() == 4 || plat_battery_charging() >= 1;
    return (int)pct | (powered ? APP_BATTERY_CHARGING : 0);
}
