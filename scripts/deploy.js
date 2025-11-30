
async function main() {
  const FileRegistry = await ethers.getContractFactory("FileRegistry");
  const reg = await FileRegistry.deploy();
  await reg.waitForDeployment();
  console.log("Contract deployed:", await reg.getAddress());
}
module.exports = main;
