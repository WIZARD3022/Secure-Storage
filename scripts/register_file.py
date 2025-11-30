
import sys, json, hashlib
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
contract_address = "<YOUR_CONTRACT>"
abi = json.load(open("contract_abi.json"))
contract = w3.eth.contract(address=contract_address, abi=abi)

path = sys.argv[1]
content = open(path,"rb").read()
h = hashlib.sha256(content).hexdigest()

acct = w3.eth.account.from_key("<PRIVATE_KEY>")
tx = contract.functions.registerFile(path, h).build_transaction({
    "from": acct.address,
    "nonce": w3.eth.get_transaction_count(acct.address)
})
signed = acct.sign_transaction(tx)
w3.eth.send_raw_transaction(signed.rawTransaction)
print("Registered:", h)
