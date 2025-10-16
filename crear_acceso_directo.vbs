' Script VBS para crear acceso directo con icono en la carpeta del proyecto
' Se ejecuta automáticamente al iniciar run.bat por primera vez

Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Obtener ruta actual
strCurrentPath = objFSO.GetParentFolderName(WScript.ScriptFullName)

' Crear acceso directo EN LA MISMA CARPETA (no en el escritorio)
' Nombre SIN emojis para evitar problemas de codificación
Set objShortcut = objShell.CreateShortcut(strCurrentPath & "\Iniciar Sistema Simulacion.lnk")
objShortcut.TargetPath = strCurrentPath & "\run.bat"
objShortcut.WorkingDirectory = strCurrentPath
objShortcut.Description = "Sistema de Simulacion - Variables Aleatorias y Monte Carlo - Por Antonio Az"
objShortcut.WindowStyle = 1

' Si existe un icono personalizado, usarlo
strIconPath = strCurrentPath & "\icon.ico"
If objFSO.FileExists(strIconPath) Then
    objShortcut.IconLocation = strIconPath & ",0"
Else
    ' Usar icono matemático de Windows
    objShortcut.IconLocation = "%SystemRoot%\System32\shell32.dll,21"
End If

objShortcut.Save

' NO mostrar mensaje, crear silenciosamente