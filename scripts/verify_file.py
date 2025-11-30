
import sys, json, hashlib
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
contract_address = "<YOUR_CONTRACT>"
abi = json.load(open("contract_abi.json"))
contract = w3.eth.contract(address=contract_address, abi=abi)

path = sys.argv[1]
content = open(path,"rb").read()
h = hashlib.sha256(content).hexdigest()

stored, ts = contract.functions.verifyFile(path).call()
print("Local :", h)
print("Remote:", stored)
print("Match :", h == stored)
