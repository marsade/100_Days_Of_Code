# Day 48 - Selenium
When selenium locates a particular element, it wont actually print out hte html. it will give you as a selenium element.
`
<selenium.webdriver.remote.webelement.WebElement (session="9598180d-4699-44b7-9290-f47y3vyy2o1", element="d50b1234-4308-4502-a62b-80ad262dd449")>
`
Now if you want to its various attributes or text ot tag name, then you will have to do that using the dot
```python
search_bar.get_attribute("placeholder")
```
