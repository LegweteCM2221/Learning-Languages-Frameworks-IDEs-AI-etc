#this is a file that will be used to launch multile apps at the same time 
import subprocess

subprocess.Popen("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Google Chrome.lnk", shell=True)
subprocess.Popen("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Edge.lnk", shell=True)