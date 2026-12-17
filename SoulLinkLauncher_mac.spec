# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['launch_soullink.py'],
    pathex=[],
    binaries=[],
    datas=[('soullink_p1.lua', '.'), ('soullink_hub.py', '.')],
    hiddenimports=['soullink_hub', 'stun_p2p'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='SoulLinkLauncher',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='SoulLinkLauncher',
)

app = BUNDLE(
    coll,
    name='SoulLinkLauncher.app',
    icon=None,  # Optional: replace with 'your_icon.icns'
    bundle_identifier='com.soullink.launcher',
    info_plist={
        'NSAppleEventsUsageDescription': 'Soul Link Launcher needs Automation access to load Lua scripts and position mGBA windows.',
    },
)