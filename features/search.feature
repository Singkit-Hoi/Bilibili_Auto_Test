Feature: Bilibili Video Search
  As a Visitor (User without login)
  I want to search for technical tutorials
  So that I can learn automation

  Scenario: Search and enter the first video
    Given I open the Bilibili Homepage
    When I enter keyword "Selenium Python" into search box
    And I click the search button
    And I click the first search result
    Then I should see the video playing page