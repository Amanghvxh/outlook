const fs = require('fs');

const emails = [];
let id = 1;

const senders = [
  { name: "vUWS Moodle", avatar: "VM" },
  { name: "WSU Student Services", avatar: "WS" },
  { name: "WSU IT Support", avatar: "IT" },
  { name: "WSU Library", avatar: "WL" },
  { name: "WSU Events", avatar: "WE" },
  { name: "WSU Clubs & Societies", avatar: "WC" },
  { name: "Dr. Sarah Mitchell", avatar: "SM" },
  { name: "Prof. Michael Chen", avatar: "MC" },
  { name: "Dr. James Wong", avatar: "JW" },
  { name: "Dr. Emma Thompson", avatar: "ET" },
  { name: "Prof. David Kumar", avatar: "DK" }
];

const courses = [
  "COMP1005 - Programming Fundamentals",
  "COMP2004 - Computer Networking",
  "COMP2020 - Technologies for Web Applications",
  "COMP2027 - Cyber Security",
  "INFO2004 - Cyber Crime and Social Engineering",
  "INFO2006 - Usable Security",
  "INFO2008 - Cyber Incident Response and Risk Management",
  "INFO3002 - Ethical Hacking Principles and Practice",
  "INFO3014 - Digital Investigations and Forensics",
  "INFO3016 - Cyber Security and Behaviour Community Placement",
  "BEHV1025 - Usable Design",
  "BEHV1026 - Cyber Behaviour",
  "BEHV3018 - Psychology and the Online World",
  "HUMN1064 - Digital Identities",
  "INFS1016 - Digital Transformation",
  "MATH2006 - Experimental Design and Analysis",
  "COMP1013 - Analytics Programming"
];

console.log("Email generation script loaded");
