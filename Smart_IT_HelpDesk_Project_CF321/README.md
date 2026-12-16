# Smart IT Help Desk (CF321 - Knowledge Representation and Reasoning)

## 1. Problem Definition
Universities receive hundreds of technical support tickets daily from students and staff. Manually routing each reported issue to the right technical team wastes time and causes delays.

The **Smart IT Help Desk** is an intelligent OWL-based knowledge system built in **Protégé**. Given a reported issue and the university service it affects, the system uses a logical property chain axiom to automatically infer which support team is responsible for resolving the ticket.

## 2. Ontology Structure (`smart_helpdesk.owl`)
- **Classes:**
  - `Issue` (with subclasses `SoftwareIssue` and `NetworkIssue`)
  - `Service`
  - `SupportTeam`
- **Object Properties:**
  - `affectsService` (`Issue` -> `Service`): Links a reported issue to the affected system/service.
  - `supportedBy` (`Service` -> `SupportTeam`): Links a service to the team responsible for maintaining it.
  - `assignedToTeam` (`Issue` -> `SupportTeam`): **Inferred property** defined via the property chain axiom:
    `affectsService o supportedBy -> assignedToTeam`
- **Data Properties:**
  - `ticketId` (`xsd:string`)
  - `teamEmail` (`xsd:string`)

## 3. How to Open and Reproduce Results in Protégé
1. Open **Protégé Desktop** (5.5 or higher).
2. Click **File -> Open...** and select `smart_helpdesk.owl`.
3. From the top menu, select **Reasoner -> HermiT**, then click **Reasoner -> Start reasoner**.
4. Navigate to the **Individuals by class** tab and select `Login_Error`. Under **Property assertions**, an inferred yellow highlight `assignedToTeam LMS_Team` appears automatically.
5. Open the **DL Query** tab, check **Individuals**, enter `assignedToTeam value LMS_Team`, and click **Execute** to verify the inferred result.

## 4. Test Cases
| Test Case | Input Facts | Expected Inferred Result | Actual Result |
| :--- | :--- | :--- | :--- |
| **TC-01 (Standard Inference)** | `Login_Error` `affectsService` `LMS_Portal`; `LMS_Portal` `supportedBy` `LMS_Team` | `assignedToTeam(Login_Error, LMS_Team)` | Passed (`LMS_Team` inferred) |
| **TC-02 (Network Inference)** | `Slow_Internet` `affectsService` `Campus_WiFi`; `Campus_WiFi` `supportedBy` `Network_Team` | `assignedToTeam(Slow_Internet, Network_Team)` | Passed (`Network_Team` inferred) |
| **TC-03 (Dynamic Fact Change)** | Change `Login_Error` `affectsService` from `LMS_Portal` to `Campus_WiFi` and synchronize reasoner | `assignedToTeam(Login_Error, Network_Team)` | Passed (Updates to `Network_Team`) |