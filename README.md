# pearos-usb-eject-like-mac
macOS-style USB Desktop Icons and Drag-to-Eject Support for pearOS
macOS-style USB Desktop Icons and Drag-to-Eject Support for pearOS

I have implemented macOS-style USB drive management for pearOS running KDE Plasma 6.7.4.
Features

    Automatic mounting of USB storage devices.

    Automatic USB drive icons on the desktop.

    Drag-and-drop support for USB desktop icons.

    The PearDock Trash icon changes into an eject icon when dragging a USB drive.

    Dropping the USB icon onto the Trash unmounts the USB filesystem instead of deleting the desktop shortcut.

    Desktop icons automatically disappear after unmounting.

Dependencies

    Python 3

    udiskie

    UDisks2

    lsblk

    PearDock

Tested environment

    pearOS

    KDE Plasma 6.7.4

The implementation has been successfully tested on my system.

Currently, the eject function unmounts the USB filesystem without powering off the entire USB device.

I would like to contribute this feature to the pearOS community and hope it can be integrated into a future PearDock release.
