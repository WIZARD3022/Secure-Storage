
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract FileRegistry {
    struct FileRecord { string fileHash; uint256 timestamp; }
    mapping(string => FileRecord) public records;

    function registerFile(string memory filename, string memory fileHash) public {
        records[filename] = FileRecord(fileHash, block.timestamp);
    }

    function verifyFile(string memory filename) public view returns (string memory, uint256) {
        FileRecord memory r = records[filename];
        return (r.fileHash, r.timestamp);
    }
}
