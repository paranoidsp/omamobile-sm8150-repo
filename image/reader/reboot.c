/* SPDX-License-Identifier: MIT
 * reboot-bootloader in the reader image: restart into Fastboot Mode, which busybox's reboot can't ask for.
 * Without a C library, so that any clang makes it, on any computer: sync(), then
 * reboot(LINUX_REBOOT_MAGIC1, LINUX_REBOOT_MAGIC2, LINUX_REBOOT_CMD_RESTART2, "bootloader"), then exit(1). */
static long call(long nr, long a, long b, long c, const char *d)
{
	register long x8 __asm__("x8") = nr, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c;
	register const char *x3 __asm__("x3") = d;
	__asm__ volatile("svc 0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3) : "memory", "cc");
	return x0;
}

void _start(void)
{
	call(81, 0, 0, 0, 0);                                                   /* sync */
	call(142, 0xfee1deadL, 672274793L, 0xa1b2c3d4L, "bootloader");          /* reboot */
	for (;;)
		call(93, 1, 0, 0, 0);                                           /* exit: it was refused */
}
