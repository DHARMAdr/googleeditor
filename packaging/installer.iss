; installer.iss - builds the standalone Windows installer (GoogleEditor-v<ver>-Setup.exe) via Inno Setup.
; Installs into user AppData (no admin rights required), creates Start Menu & optional Desktop shortcut.

#define AppName "Google Editor"
#define AppExe "GoogleEditor.exe"
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{8E4A9D21-7C3B-4F6E-9A12-5B8D0E3F4C90}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=DHARMAdr / Google Editor
AppPublisherURL=https://github.com/DHARMAdr/googleeditor
VersionInfoVersion={#AppVersion}.0
VersionInfoProductName={#AppName}
VersionInfoDescription={#AppName} Standalone Installer
UninstallDisplayName={#AppName} {#AppVersion}
DefaultDirName={localappdata}\Programs\GoogleEditor
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=GoogleEditor-v{#AppVersion}-Setup
SetupIconFile=icon.ico
Compression=lzma2/fast
SolidCompression=no
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=yes

[Files]
Source: "..\dist\GoogleEditor\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Run]
Filename: "{app}\{#AppExe}"; Description: "Launch Google Editor"; Flags: nowait postinstall skipifsilent
