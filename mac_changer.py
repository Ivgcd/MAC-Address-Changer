#!/usr/bin/evn python

import subprocess
import optparse       #take arrugement from the user and write code acc. to that
import re

def get_arguments():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface", help="interface to change its MAC address")
    parser.add_option("-m", "--mac", dest="new_mac", help="new MAC address")
    (options, arguments) = parser.parse_args()
    if not options.interface:
        parser.error("[-] Please specify an interface, --help for more info")
    elif not options.new_mac:
        parser.error("[-] Please specify a new MAC address, --help for more info")
    return options


def change_mac(interface, new_mac):
    print("[+] changing MAC address for " + interface + " to " + new_mac)
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])

def get_current_mac(interface):

    ifconfig_result = subprocess.check_output(["ifconfig", interface])
    mac_address_result = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w" , ifconfig_result)      #we have to convert the byte object to the string and we use thr str because it do not reade the string with the byte object unless python 2
    if mac_address_result:
       return mac_address_result.group(0)         #group(0) is use to print the first argument and result
    else:
        print("[-] MAC address not found")

# parser = optparse.OptionParser()
# #parser is the child and optionparser is the class object which help the child and help to teach this child
#
#
# parser.add_option("-i", "--interface", dest="interface", help="interface to change its MAC address")
# parser.add_option("-m", "--mac", dest="new_mac", help="new MAC address")
# #-i is the arg which is given by the use and desh is use to name that -i can also be represented as the interface
# #help is use for giving the instruction to the user
#
# (options, arguments) = parser.parse_args()
#
# interface = options.interface
# new_mac = options.new_mac

options = get_arguments()
current_mac = get_current_mac(options.interface)
print("current MAC = " + str(current_mac))

change_mac(options.interface, options.new_mac)

current_mac = get_current_mac(options.interface)
if current_mac ==options.new_mac:
    print("[+] MAC address changed to " + current_mac)
else:
    print("[-] MAC address not changed  " )

# interface = input("interface > ")     #raw_input for use the code for the python2.7 we will execute the code in the terminal
# new_mac = input("new MAC > ")


# print("[+] changing MAC address for " + interface + " to "  + new_mac)

# subprocess.call("ifconfig " + interface + " down", shell=True)
# subprocess.call("ifconfig " + interface + " hw ether " + new_mac, shell=True)
# subprocess.call("ifconfig " + interface + " up", shell=True)         #(ctrl+/)



# subprocess.call(["ifconfig", interface, "down"])
# subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
# subprocess.call(["ifconfig", interface, "up"])



# ifconfig_result = subprocess.check_output(["ifconfig" , options.interface])
# print(ifconfig_result)
# mac_address_result = re.search(re"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w" , ifconfig_result)
# if mac_address_result:
#     print(mac_address_result.group(0))         #group(0) is use to print the first argument and result
# else:
#     print("[-] MAC address not found")