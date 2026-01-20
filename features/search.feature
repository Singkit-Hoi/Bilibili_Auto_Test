Feature: Bilibili Video Search
  As a Visitor (User without login)
  I want to search for technical tutorials
  So that I can learn automation

  Scenario: Search for Selenium tutorial
    Given I open the Bilibili Homepage
    When I enter keyword "Selenium automation" into search box
    And I click the search button
    Then I should see search results in a new window